# r=5
# for i in range(5
#         ,-1,-1):
#     for j in range(0,r+2):
#         if (i==1 and j%3==0) or (i-2==j) or(i+j==8) or (i==0 and j%3!=0) :
#             print("*",end=" ")
#         elif(i==2 and j==2) or (i==2 and j==3) or (i==2 and j==4):
#             print("@",end=" ")
#         else:
#             print("-",end=" ")
#     print()
#------------------------------------------------------------------------
# # perfect numbe rprogram
# # def check_perfect(num):
# #     sum=0
# #     for i in range(1,num):
# #         if num%i==0:
# #             sum+=i
# #     return sum
# # if __name__=="__main__":
# #     n=6
# #     sum=check_perfect(n)
# #     if(sum==n):
# #         print("perfect")
# #     else:
# #         print("not perfect")
#
#----------------------------------------------------------------------------------------------------------------
# def check_perfect(num):
#     sum=0
#     for i in range(1,num):
#         if num%i==0:
#             sum+=i
#     return sum
# if __name__=="__main__":
#     for i in range(1,10000):
#         n = i
#         sum = check_perfect(n)
#         if (sum == n):
#             print(n)
#
##---------------------------------------------------------------------------------------------------------------------
# #check for palindrome
# # def reverse(num):
# #     res=0
# #     while num>0:
# #         rem=num%10
# #         res=(res*10)+rem
# #         num=num//10
# #     return res
# # if __name__=="__main__":
# #     n=12321
# #     sum=reverse(n)
# #     print(sum)
# #     if(sum==n):
# #         print("palindrome")
# #     else:
# #         print("not palindrome")
#
#---------------------------------------------------------------------------------------------------------------
#palindrome with range 1 to 10000
# def reverse(num):
#     res=0
#     while num>0:
#         rem=num%10
#         res=(res*10)+rem
#         num=num//10
#     return res
# if __name__=="__main__":
#     for i in range(1,10000):
#         n = i
#         sum = reverse(n)
#
#         if (sum == n):
#             print(n)
#
#-----------------------------------------------------------------------------------------------------------
#palindrome of first 50
# def palin(num):
#     res=0
#     while num>0:
#         rem=num%10
#         res=(res*10)+rem
#         num=num//10
#     return res
# if __name__=="__main__":
#     count=1
#
#     k=1
#     while(count<=50):
#         num=k
#         rev=palin(num)
#         if num==rev:
#             print(count,"==",num)
#             count+=1
#         k+=1
#---------------------------------------------------------------------------------------------
#paindomr sum
# def palin(num):
#     res = 0
#     while num > 0:
#         rem = num % 10
#         res = (res * 10) + rem
#         num = num // 10
#     return res
# if __name__ == "__main__":
#     x=int(input("enter X:  "))
#     count = 0
#     sum=0
#     k = 1
#     while (count < x+1):
#         num = k
#         rev = palin(num)
#         if num == rev:
#             sum+=num
#             count += 1
#         k += 1
#         if count==x:
#             print(int(sum/x))
#             break
#---------------------------------------------------------------------------
#wap to total factor
# num=int(input("enter num:-----"))
# count=0
# i=1
# while(i<=num):
#  if num%i==0:
#       count+=1
#  i+=1
# print("factors of",num,"is",count)
#-----------------------------------------------------------
# def prime(num):
#     for i in range(2,num):
#         if num%i==0:
#             print("not a prime")
#             return
#         else:
#             pass
#     print("prime")
# prime(78)
#---------------------------------------------------------------------------------
#wap to total factor
# num=int(input("enter num:-----"))
# count=0
# i=1
# while(i<=num):
#  if num%i==0:
#       count+=1
#  i+=1
# if count<=2:
#      print("prime")
#
# else:
#      print("not prime")
#----------------------------------------------------------------------------------
# def cofact(num):
#     count = 0
#     i = 1
#     while (i <= num):
#         if num % i == 0:
#             count += 1
#     i += 1
#     return count
# for k in range(1,10):
#     num=k
#     count=cofact(num)
#     if count>2:
#       print(i)
#--------------------------------------------------------------------------------------------
# r=5
# for i in range(1,r+1):
#     for j in range(1,r-i+1):
#         print("*",end=" ")
#     for j in range(1,i+1):
#         print(" ",end=" ")
#     for j in range(5,r-i,-1):
#         print(" ",end=" ")
#     for j in range(i,r):
#         print("*",end=" ")
#     print()
#
# for i in range(r-1,0,-1):
#     for j in range(1,r-i+1):
#         print("*",end=" ")
#     for j in range(1,i+1):
#         print(" ",end=" ")
#     for j in range(5,r-i,-1):
#         print(" ",end=" ")
#     for j in range(i,r):
#         print("*",end=" ")
#     print()
# * * * * * * * *
# * * * * * *
# * * * *
# * *
#
# * *
# * * * *
# * * * * * *
# * * * * * * * *
#--------------------------------------------------------------------------------
# r=5
# k=1
# for i in range(1,r+1):
#     for j in range(1,i+1):
#         if k%2!=0:
#            print(chr(k+64),end=" ")
#         else:
#            print(chr(k+96),end=" ")
#
#         k+=1
#     print()
#_________________________________________________________________________________________
# def cofact(num):
#     count = 0
#     i = 1
#     while (i <= num):
#         if num % i == 0:
#             count += 1
#         i += 1
#     return count
# sum=0
# x=int(input("enter no:"))
# for k in range(1,x):
#     num=k
#     count=cofact(num)
#     if count>2:
#       sum+=k
# print(sum/x)
# #------------------------------------------------------------------------------------------
# def rev(nu):
#     num = nu
#     res = 0
#     while num > 0:
#         rem = num % 10
#         res = (res * 10) + rem
#         num = num // 10
#     return res == nu
# if __name__ == "__main__":
#     num = 1
#     r = int(input("Enter number of rows: "))
#     for i in range(1, r + 1):
#         count = 0
#         while count < i:
#             if rev(num):
#                 print(num, end=" ")
#                 count += 1
#             num += 1
#         print()
#-----------------------------
#wap to count the total digit from given number

# def rev(num):
#     res=0
#     count=0
#     while num>=0:
#         num//=10
#         if num!=0:
#             count+=1
#     print(count)
# rev(1234)
# #-------------------------------------------------------

#wap to check whether the given number is armstrong or not
# def check_digit(num):
#     count=0
#     while num!=0:
#         num//=10
#         count+=1
#     return count
#
#
# def check_arm(num):
#     res =0
#     digit=check_digit(num)
#     while num!=0:
#         rem=num%10
#         res=res+rem**digit
#         num//=10
#     return res
# if __name__=="__main__":
#     for k in range(0,1000):
#         num=k
#         res=check_arm(num)
#         if res==num:
#             print(num)
#
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9
# 153
# 370
# 371
# 407
#wap to check whether given number is desariem number or not
# def check_digit(num):
#     count=0
#     while num!=0:
#         num//=10
#         count+=1
#     return count
#
#
# def check_arm(num):
#     res =0
#     digit=check_digit(num)
#     while num!=0:
#         rem=num%10
#         res=res+rem**digit
#         num//=10
#         digit-=1
#     return res
# if __name__=="__main__":
#     for k in range(0,1000):
#         num=k
#         res=check_arm(num)
#         if res==num:
#             print(num)
# def digit_number(num):
#      count=0
#      while num!=0:
#          num//=10
#          count+=1
#      return count
# def arm(num):
#     res=0
#     digit=digit_number(num)
#     while num!=0:
#         rem=num%10
#         res=res+rem**digit
#         num//=10
#         digit-=1
#     return res
# if __name__=="__main__":
#     num=135
#     rev=arm(num)
#     if rev==num:
#         print("desarium number")
#     else:
#         print("Not desarium NUmber")

# def neon(num):
#     sqr=num*num
#     res=0
#     while sqr!=0:
#         rem=sqr%10
#         res+=rem
#         sqr//=10
#     return res==num
# if __name__=="__main__":
#     for k in range(1,100):
#         num=k
# 
#         if (neon(num)):
#             print(num)







