// class basicAry{
//     public static void main(String[] args) {
//         int a[]={1,2,3,4,5};

//         int c=a.length;
//         System.out.println(c);
//     }
// }


// class basicAry{
//     public static void main(String[] args) {
//         int a[]={2,2,2,3,4};

//         int o=0;
//         for(int i=0;i<5;i++)
//             if (a[i]==2){
//                 o++;

//             }
//         System.out.println(o);
//     }
// }

// class basicAry{
//     public static void main(String[] args) {
//         int a[]={2,3,4,5};

//         int o=0;
//         for(int i=0;i<4;i++)
//             if (2<a[i]){
//                 o++;

//             }
//         System.out.println(o);
//     }
// }

// class basicAry{
//     public static void main(String[] args) {
//         int a[]={1,2,3};
//         int b[]={4,5,6,7,8};

//         int m=a.length;
//         int n=b.length;
//         int c[]=b;
//         int small=m;
//         if (m>n){
//             c=a
//             small=n;
//         }
//         

//         for (int i=0;i<s;i++){
//             c[i]=a[i]+b[i];
            
//         }
//         for(int p=0;p<l;p++){
//             System.out.println(c[p]);
//         }

//     }
// }

// class basicAry {
//     public static void main(String[] args) {
//         int a[] = {1, 2, 3};
        
        
//         boolean l = false; 
        
//         for (int i = 0; i < 3; i++) {
            
//             if (a[i] == 1) { 
//                 l = true; 
//                 break;    
//             }
//         }
        
       
//         if (l) {
//             System.out.println("yes it is ");
//         } else {
//             System.out.println("no it isnt ");
//         }
//     }
// }
class basicAry {
    public static void main(String[] args) {
        int a[] = {1, 2, 3};
        
        
        boolean l = false; 
        
        for (int i = 0; i < 3; i++) {
            
            if (a[i] == 1 ) { 
                l = true; 
                break;    
            }
            if(a[i]==2){
                l=true;
                break;

            }
        }
        
       
        if (l) {
            System.out.println("yes it is ");
        } else {
            System.out.println("no it isnt ");
        }
    }
}








