class 2dim{

    public static void main(String[] args) {
        
         // int a[][] = {
        //     {1,2,3,4},
        //     {5,6,6,5},
        //     {4,3,2,1}
        // };
        // int o = a.length;
        // int k = a[0].length;

        // for(int i = 0;i<o;i++)
        // {
        //     for(int j = 0;j<k;j++)
        //     {
        //         System.out.print(a[i][j]+" ");
        //     }
        //     System.out.println("");
        // } -->

            int a[][] = {
            {1000,2000,3000,4000},
            {25,56,85,95,77,79},

        };
        int o = a.length;

        for(int i = 0;i<o;i++)
        {
            int k = a[i].length;
            for(int j = 0;j<k;j++)
            {
                System.out.print(a[i][j]+" ");
            }
            System.out.println("");
        }
    }

}