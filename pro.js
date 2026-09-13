var a = ['vijay','raam','shyam','mohan']
var k = 0

function ab(){
    console.log(a[k])
    k+=1
    if(k<4)
    {
        ab()
    }
}
ab()