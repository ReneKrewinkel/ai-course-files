import http from 'node:http';
import {createLab,LabError} from './service-core.mjs';
const app=createLab({reviewToken:process.env.LAB_REVIEW_TOKEN??''});
const send=(res,status,data)=>{res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store'});res.end(JSON.stringify(data));};
const server=http.createServer(async(req,res)=>{
    try{
        if(req.method==='GET'&&req.url==='/health')return send(res,200,{status:'ok',mode:'fixture'});
        if(req.method!=='POST')throw new LabError('METHOD_NOT_ALLOWED',405);
        if(!(req.headers['content-type']??'').toLowerCase().startsWith('application/json'))throw new LabError('CONTENT_TYPE',415);
        let size=0;const chunks=[];
        for await(const chunk of req){size+=chunk.length;if(size>32768){send(res,413,{error:{code:'BODY_TOO_LARGE'}});return;}chunks.push(chunk);}
        let data;try{data=JSON.parse(Buffer.concat(chunks).toString('utf8'));}catch{throw new LabError('INVALID_JSON');}
        send(res,200,await app(req.url,data,req.headers));
    }catch(error){send(res,error instanceof LabError?error.status:500,{error:{code:error instanceof LabError?error.message:'INTERNAL_ERROR'}});}
});
server.requestTimeout=15000; server.headersTimeout=10000;
server.listen(Number(process.env.PORT??8080),process.env.HOST??'127.0.0.1',()=>console.log('Fixture lab ready'));
