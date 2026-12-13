const fs=require('fs'),vm=require('vm')
let s=fs.readFileSync(process.argv[2]||'index.html','utf8').split('<script>')[1].split('</script>')[0]
vm.runInNewContext(s.slice(0,s.indexOf('const ctx'))+`
for(let i=0;i<6144;i++){
 try{step()}catch(e){console.log(i,pc.toString(16),a,x,y,m[253]);throw e}
 if(m[253]*256+m[251]!==((i+1)%6144)) throw Error("frame "+i); if(i%512===511)console.log(i,m[253],m[251],m[54272],m[54279],m[54286],new Set(m.slice(1024,1904)).size)
}`,{document:{querySelector:()=>({})},console,atob})
