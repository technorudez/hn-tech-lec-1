// class array{
//     public static void main(String[] args) {
//         int b[]= {10,20,30,40,76,89,43,79};
//         int o=b.length;
//         // b.length puts the no of elements of b directly
//         for(int i=0;i<o;i++)
//         {
//             System.out.println(b[i]);
//         }

//         String name[]= {"Dhruvi","Hetvi","Rudra","Kavya"};
//         long mobile[]={9090909090l,8989898989l,7878787878l,6767676767l};
//         //l compulsory at the end of number to define long
//         int t=name.length;
//         for(int i=0;i<t;i++)
//         {
//             System.out.println(name[i]+"-"+mobile[i]);
//         } 

//         int i[]={10,20,30,40};
//         int k[]={11,22,33,44};
//         int m=i.length;
//         //to make new array
//         int n[]=new int[m];//m elements ni length no array banyo
//         System.out.println(n[0]);
//         for(int j=0;j<4;j++)
//         {
//             System.out.println(i[j]+k[j]);

//         }



//     }
// }
//hw
//take an array of some elements and take value from user and ee value krta bdhi moti values print thavi joiye
//take two values from user and ee values na range ni vache vadi values print thavi joiye
//50 values ma thi hughest print kto
//50 me se seconf highest vale
//ascending order of thet 50 values
//user thi number levano and ee number thi svthi najik kai value che e print krvanu
//user thi number levano and print eni najik thi just next moti value
//
//check array is palindrome or not
//two arrays find common nos among them
//pehle array me no hona chaiye dusre me nahi hona chahiye vese nos print kro
//b-a
//aUb
//aUallb(sare nos even if repeat hota ho)

// class array{
//     public static void main(String[] args) {
//         int b[]={1,2,3,3,2,1};
//         int o=b.length;
//         boolean a=true;
//         for(int i=0;i<o;i++){
//             if (b[i]!=b[o-i-1]) {
//                 System.out.println("It is not a palendrome");
//             flag=false;
//                 break;
//             }
//      if(a) {     
//                 System.out.println("is a palendrome");
//                 break;
//}
//             }
//         }

//     }


// }

// class array{
//     public static void main(String[] args) {
//         int b[]={1,2,3,4,5};
//         int x[]={3,4,5,6,7,};
//         int o=b.length;
//         int c=x.length;
//         for(int i=0;i<o;i++){
//             for (int y=0;y<c;y++) {
//                 if (b[i]==x[y]){
//                     System.out.println(b[i]);
//                 }
                
//             }
//         }

//     }


// }

class array{
    public static void main(String[] args) {
        int a[]={1,2,3,4,5};
        int b[]={3,4,5,6,7,};
        int o=a.length;
        int c=b.length;
        for(int i=0;i<o;i++){
            boolean k= true;
            for (int y=0;y<c;y++) {
                if (a[i]==b[y]){
                    
                    k=false;
                    break;
                
                }
            }
            if(k){
                System.out.println(a[i]);
            }
            
        }

    }


}



