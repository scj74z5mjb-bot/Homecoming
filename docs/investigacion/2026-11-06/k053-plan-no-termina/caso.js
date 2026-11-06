window.CASO=()=>{S=sample();S.tourDone=true;S.salary=650000;S.essentials=380000;S.budget=121000;S.method='snowball';
S.debts=[{id:'d1',name:'Préstamo',type:'loan',balance:3000000,apr:36.48,min:80000,due:15,ins:0},
{id:'d2',name:'Microcrédito',type:'loan',balance:800000,apr:51.51,min:40000,due:5,ins:0}];
S.payments=[];S.fund={balance:0,monthly:0,log:[]};save();render(true);};
window.REGLA_C=()=>{const src=simulate.toString().replace(/if\(full&&carry===0&&month>2&&balance>=opening-\.005\)return\{[^}]*\};/,'');if(src===simulate.toString())throw 'no cambió';window.simulate=eval('('+src+')');render(true);};
