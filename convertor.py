# def convertor(usd_dollor):
#     inr_to_usd = usd_dollor * 83
#     print(inr_to_usd)
# convertor(1)
# convertor(1000)
# def nums(odd , even):
#     if nums%2 == 0:
#         print("even")
#     else:
#         print("odd")
# nums(1,2)
# def nums(odd, even):
#     if even % 2 == 0:
#         print("even")
#     else:
#         print("odd")

# # Example usage
# nums(1, 2)  # This will check the 'even' variable
def show(n):
    if (n==0):
        return
    print(n)
    show(n-1) 

show(5)