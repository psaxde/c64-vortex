const fs=require('fs'),vm=require('vm'),assert=require('assert')
let s=fs.readFileSync('game.html','utf8').split('<script>')[1].split('</script>')[0]
vm.runInNewContext(s.slice(0,s.indexOf('const ctx'))+`
function tick(mask=0){m[0xdc00]=255-mask;step()}
tick();assert.equal(m[224],0)
for(const win of [false,true]){
 tick();tick(16);assert.equal(m[224],3)
 for(let i=0;i<2000&&m[224]===3;i++){
 let target=m[(win?0x4800:0x4900)+m[229]]
 tick(target<m[227]?4:target>m[227]?8:0)
 }
 console.log(m.slice(224,231));assert.equal(m[224],win?2:1)
}`,{document:{querySelector:()=>({})},console,atob,assert})
