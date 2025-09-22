hairstyle =["bowl","topflat","simple","pixie","cobra","spike"]
prices = [50,30,60,80,90,10]
last_week = [3,2,1,2,5,1] # people went to purchased this hairstyle
#total_price
total_price = 0
for price in prices:
    total_price += price
    print(total_price)
# total price # list comprenshive
total_prices = sum( price for price in prices)
print(total_prices)
#average_price
average_price= total_prices/len(prices)
print(average_price)
#Reduce 5 rupeess in each items
New_price=[price-5 for price in prices]
print(New_price)
#total_revenue
total_revenue = sum(prices[price]*last_week [price] for price in range(len(hairstyle)) )
print(total_revenue)
#average_+daily_revenue
average_daily_revenue = total_revenue/ len(hairstyle)
print(average_daily_revenue )
#find cut_under_30
cut_under_30 = [hairstyle[i] for i in range(len(New_price)) if New_price[i] < 30 ] 
for i in range(len(New_price)):
    if New_price[i] < 30 :
        cut_under_30 += hairstyle[i]
        
    
print(cut_under_30)
