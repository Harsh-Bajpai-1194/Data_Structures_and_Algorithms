class Solution:
    def addDigits(self, num: int) -> int:
        num1=num
        n=len(str(num))
        digit_sum=0
        while(num1>=10):
            digit_sum=0
            while(num1>0):
                digit_sum=digit_sum+num1%10
                num1=num1//10
            num1=digit_sum
        return num1