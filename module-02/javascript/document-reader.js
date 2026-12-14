import {readdirSync,readFileSync} from 'node:fs';
import {join} from 'node:path';
export const readDocuments = directory => readdirSync(directory,{withFileTypes:true}).filter(f=>f.isFile() && f.name.endsWith('.md')).sort((a,b)=>a.name.localeCompare(b.name)).map(f=>({source:f.name,text:readFileSync(join(directory,f.name),'utf8')}));
