const S=[t=>{lit(NIGHT,()=>{full('#1a2a50');shine(900,500,900,'#96b9ff',.5);head(300,520,.85,t,{talk:1});head(800,520,.85,t,{brow:1,mouth:'frown',look:-1});lit(DAY,()=>{head(300,1220,.85,t,{eye:1.3,mouth:'open',brow:-.8});});lit(FIRE,()=>head(800,1220,.85,t,{hair:'short',hc:'#3a3a40',beard:.25,mouth:'smile',brow:.5}))})},
t=>{dunes3(t,0);lit(DAY,()=>{man3(300,1500,.95,t,{});man3(760,1500,.95,t,{coat:'#b08a5a',tee:'#c8d0d8',la:[.7,.9],ra:[.7,.9],f:{eye:1.3,mouth:'open'}})})},
t=>{tomb3(t);lit({...FIRE,x:1,key:'#dfe8ff',rim:'#ffffff'},()=>statue(560,1300,1.05,t,{eye:.0}));lit(FIRE,()=>man3(250,1420,.34,t,{}))},
t=>{city3(t);roof3(t);hero3(500,1490,1,t)},t=>{bed3(t)},t=>{muse3(t)}];
