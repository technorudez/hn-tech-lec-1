// class twodim1{
//     public static void main(String[] args) {
        
    
//     int a[][] = {
//             {1,2,2,1},
//             {2,3,3,2},
//             {3,4,7,3},
            
//         };
//         int o = a.length;
//         boolean l=true;
//         for(int i = 0;i<o;i++)
//         {
            
//             int k = a[i].length;
//             for(int j = 0;j<k/2;j++)
//             {
//                 if(a[i][j]!=a[i][k-1-j]){
//                     l=false;
//                     System.out.println("not pal");  
//                     break;
//                 }
                
//             }
            
//         }
//         if(l){
//             System.out.println("pal");
//         }
//     }
// }


// class twodim1{
//     public static void main(String[] args) {
        
    
//     int a[][] = {
//             {1,2,2,1},
//             {2,3,3,2},
//             {2,3,3,2},
//             {1,2,2,1}
//         };
//         int o = a.length;
//         boolean l=true;
//         int k = a[i].length;
//         for(int j = 0;j<k;j++)
//         {
            
//             
//             for(int i = 0;i<o;i++)
//             {
//                 if(a[i][j]!=a[o-1-i][j]){
                    
//                     l=false;
                      
//                     break;
//                 }
                
//             }
            
//         }
//         if(l){
//             System.out.println("pal");
//         }
//         else{
//             System.out.println("not pal");
//         }
//     }
// }


// class twodim1{
//     public static void main(String[] args) {
        
    
//     int a[][] = {
//             {1,1,2,3,1,1},
//             {2,3,3,2},
//             {3,4,3,3},
            
//         };
//         int o = a.length;
        
//         int v=0;
//         for(int i = 0;i<o;i++)
//         {
            
//             int k = a[i].length;
//             for(int j = 0;j<k/2;j++)
//             {
//                 if(a[i][j]!=a[i][k-1-j]){
                    
//                     v++;
//                     break;
                    
//                 }
            
//             }
            
//         }
        
//         System.out.println(o-v);
//     }
// }

// class twodim1 {
//     public static void main(String[] args) {
//         int a[][] = {
//             {1,2,2,1},
//             {2,3,3,2},
//             {2,3,8,2},
//             {1,2,2,1}
//         };
//         int rows = a.length;
//         int colm = a[0].length;
//         int notcolmcount = 0;
        
//         for(int j = 0; j < colm; j++) {
            
           
            
//             for(int i = 0; i < rows; i++) {
//                 if(a[i][j] != a[rows-1-i][j]) {
//                     notcolmcount++;
                    
//                     break;
//                 }
//             }
            
//         }
//         System.out.println(colm-notcolmcount); 
//     }
// }

// class twodim1 {
//     public static void main(String[] args) {
//         int a[][] = {
//             {1,2,2,1},
//             {2,3,3,2},
//             {2,3,3,2},
//             {1,2,2,1}
//         };
//         int rows = a.length;
//         int colm = a[0].length;
//         boolean yesP=true; 
//         for(int j = 0; j < colm/2; j++){
//             for(int i = 0; i < rows; i++) {
//                 if(a[i][j] != a[(rows-1-i)][(colm-1-j)]) {
//                     System.out.println("array not a palendrome");
//                     yesP=false;
//                     break;
//                 }
//             }
//         }
//         if(yesP){
//             System.out.println("palendrome"); 
//         }
//     }
// }

// class twodim1 {
//     public static void main(String[] args) {
//         int a[] = { 12,34,6,33};
//         int rows = a.length;
//         boolean Adone=true;
//         while(Adone){
//         Adone=false;
//         for(int i=0;i<rows-1;i++){

//             if (a[i]>a[i+1]){
//                 Adone=true;
//                 int k=a[i];
//                 a[i]=a[i+1];
//                 a[i+1]=k;


//             }
//         }
//         }
//         for(int i=0;i<rows-1;i++){
//             System.out.println(a[i]);
//         }
        
       
//     }
// }

// class asc{

//     public static void main(String rudra[])
//     {   
//         int u[] = {12,34,6,33,78,8,6,9,73};
//         // int a[] = {
//         //     {12,34,6,33},
//         //     {3,8,11,90},
//         //     {15,67,78,32}
//         // };
//         int o = u.length;
//         for(int j = 0;j<o;j++)
//         {
//             for(int i = 0; i < o-1;i++)
//             {
//                 if(u[i] > u[i+1])
//                 {
//                     int k = u[i];
//                     u[i] = u[i+1];
//                     u[i+1] = k;
//                 }
//             }
//         }
    
//         for(int i = 0;i<o;i++)
//         {
//             System.out.println(u[i]);
//         }

//     }

// }


// class twodim1{

//     public static void main(String rudra[])
//     {   
//         // int u[] = {12,34,6,33,78,8,6,9,73};
        
//         int u[][] = {
//             {12,34,6,33},
//             {3,8,11,90},
//             {15,67,78,32}
//         };

//         int rows= u.length;
//         int colm=u[0].length;
//         for(int j=0;j<colm;j++)
//         {
            
//             boolean flag = true;
//             while(flag)
//             {
//                 flag = false;
//                 for(int i = 0;  i< rows-1;i++)
//                 {
//                     if(u[i][j] > u[i+1][j])
//                     {
//                         flag = true;
//                         int k = u[i][j];
//                         u[i][j] = u[i+1][j];
//                         u[i+1][j] = k;
//                     }
//                 }
//             }
//         }

//         for(int i = 0;i<rows;i++)
//         {
//             for(int j = 0;j< u[i].length;j++)
//             {
//                 System.out.print(u[i][j]+" ");
//             }
//             System.out.println("");
//         }

//     }

// }



