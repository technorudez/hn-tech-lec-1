class matmul{

    public static void main(String rudra[])
    {   
        // int u[] = {12,34,6,33,78,8,6,9,73};
        
        int a[][]={
            {1,1,1},
            {1,1,1},
            {1,1,1},
        };
        int b[][]={
            {1,1,1},
            {1,1,1},
            {1,1,1},
        };
        int o[][]={
            {0,0,0},
            {0,0,0},
            {0,0,0}
        };
        
        for (int i=0;i<3;i++){  
            for (int j=0;j<3;j++){
               for(int k=0;k<3;k++){
                o[i][j]+=a[i][k]*b[k][i];
                
               }
            }    
        }
        for(int i = 0;i<3;i++)
        {
            for(int j = 0;j< 3;j++)
            {
                System.out.print(o[i][j]+" ");
            }
            System.out.println("");
        }
    }
}

    

