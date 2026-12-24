class Solution {
public:
    int bulbSwitch(int n) {
        int c=0;
        if (n>1)
        {
            for(long int i=1; i<n; i++)
            {
                if ((i*i)<=n)
                {
                    c=c+1;
                }
            }
            return c;
        }
        else
        {
            return n;
        }
    }
};