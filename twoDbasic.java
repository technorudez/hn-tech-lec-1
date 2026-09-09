// class twoDbasic {
//     public static void main(String[] args) {
//         int a[][]={
//             {1,2,3},
//             {4,5,6},
//         };
//         int o=a.length;
//         int q=a[0].length;
//         int c=0;
//         for(int i=0;i<o;i++){
//             for (int j=0;j<q;j++)
//                 c++;
//         }
//         System.out.println(c);

//     }
// }
// class twoDbasic {
//     public static void main(String[] args) {
//         int a[][]={
//             {1,2,3},
//             {4,2,6},
//         };
//         int o=a.length;
//         int q=a[0].length;
//         int c=0;
//         for(int i=0;i<o;i++){
//             for (int j=0;j<q;j++)
//                 if(a[i][j]==2){
//                 c++;
//                 }
//         }
//         System.out.println(c);

//     }
// }

// class twoDbasic {
//     public static void main(String[] args) {
//         int a[][]={
//             {1,2,3},
//             {4,5,6},
//         };
//         int o=a.length;
//         int q=a[0].length;
//         int c=0;
//         for(int i=0;i<o;i++){
//             for (int j=0;j<q;j++)
//                 if(a[i][j]>2){
//                 c++;
//                 }
//         }
//         System.out.println(c);
//     }
// }

class twoDbasic {
    public static void main(String[] args) {
        int a[][]={
            {1,2,3},
            {4,5,6}
        };
        int b[][]={
            {2,3,4},
            {2,3}
        };
        int row1=a.length;
        int col1=a[0].length;
        int row2=b.length;
        int col2=b[0].length;
        int c[][];
        if (row1>row2){
            c=new int[row1][col1];
        }
        else{
            c=new int[row2][col2];
        }
        if(col1>col2){
            c=new int[row1][col1];
        }
        else{
            c=new int[row2][col2];
        }

        int row3=c.length;
        int col3=c[0].length;

        for(int i=0;i<row3;i++){
            for (int j=0;j<col3;j++){
                

            }
        }
    }
}

