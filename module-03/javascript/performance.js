const start = performance.now();
let total = 0;
for (let i=0;i<100000;i++) total+=i;
console.log("Resultaat:",total,"Duur:",performance.now()-start,"ms");
