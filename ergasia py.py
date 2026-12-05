#used sites 
#https://www.geeksforgeeks.org/machine-learning/implementing-apriori-algorithm-in-python/?hl=en-GB
#https://www.datacamp.com/tutorial/apriori-algorithm?hl=en-GB
#https://medium.com/@ruthik654/apriori-algorithm-a-complete-guide-for-beginners-and-data-enthusiasts-0c57b9a45dc5

import pandas as pd #like in lab codes
import numpy as np #like in lab codes
df = pd.read_csv('Groceries_dataset.csv') #to read the csv file and df for dataframe to be able to work with it
# create something like a dictionary to be able to store basket items for each costumer without beraking th program
baskets_dict = {} #empty dictionary


# scan the dataframe row by row in a single loop 38,766 rows instead of 1.45  billion rows (38.766^2) by doing double loop
for index, row in df.iterrows():
    #getting all the information from csv file 
    member_id = row['Member_number']
    date = row['Date']
    item = row['itemDescription']
    
    # create a key for dictionary by member id and date
    key = (member_id, date)
    
    if key not in baskets_dict:
        # if isnt there make a new list for that key
        baskets_dict[key] = []
        
    # if its there just store it
    baskets_dict[key].append(item)

#when its finished the csv file converts all of them into sets

transactions = [set(items) for items in baskets_dict.values()]
#transactions cuz its easier to work with that and easy to remember it

print(f"we got{len(transactions)}distinct baskets")

#now i need to know all items that sold to the costumers
items_list=[]
for basket in transactions:
    for item in basket:
        items_list.append(item)

store_items = sorted(set(items_list))
#sorted list of all items sold to th estore 
print(f"the store got a {len(store_items)}distinct items")

#custom code for apriori algorithm, i guess?
#user input for minimum support and confidence as asked in the ergasia 

min_support = float(input("\ntype a min support as decimal exmpl for %10 is 0.1 and %5 is 0.05 "))
min_confidence = float(input("\ntype a min confidence as like up"))
k = 1
#for k = 1 first apriori algorithm step, praying to code will run
item_counts = {}
for basket in transactions:
    for item in basket:
        if item not in item_counts:
            item_counts[item]= 0
        item_counts[item] = item_counts[item] + 1 #counting the times each iteam appeared in baskets

L1= {}#empty table to store k = 1 items and their support values, as wanted in ergasia
rejected_count = 0
for item, count in item_counts.items():
    support = count/len(transactions)

    if support>=min_support:
        L1[frozenset([item])] = support
#frozenset to avoid duplicated sets like {milk, bread} and {bread, milk} being counted as different sets
    else:
        rejected_count = rejected_count + 1 #rejeted items as wanted in ergasia

print(f"\nthe resuls for k = 1")
print(f"total item sets that we got {len(item_counts)}")
print(f"survived single itemsets (L1) {len(L1)}")
print(f"items that didn't make it {rejected_count}")

#printing them as its wanted to be there
l1_items = list(L1.keys())
k = k + 1
candidate = set()#trying to merge them to be able to continue for k = 2 then its starts apriori algorithm and pd.merge() was hader

n = len(l1_items)
for i in range(n):
    for j in range(i + 1, n):
        pair  = l1_items[i].union(l1_items[j])

        candidate.add(pair)
print(f"\ntotal items in the candidate 2-itemsets are: {len(candidate)}")

#starting the remaining cycles from where we were , like k = 2
#hanging the varables to be able to fit for the apriori algorithms next moves
all_frequent = dict(L1)
apr_reject = 0 # min basket = min_support * len(transactions)
while len(candidate) > 0:
    #trying to count how many baskets contain each candidate
    # like total k( each time increases itself) itemsets are and bla bla 
    candidate_count = {}
    
    for cand in candidate:
        candidate_count[cand] = 0

    for basket in transactions:
        for cand in candidate:
            if cand.issubset(basket):
                candidate_count[cand] = candidate_count[cand] + 1

    #min support like at k=1
    Lk = {} # Lk cuz for late k
    rejected_count = 0
    for cand, count in candidate_count.items():
        support = count / len(transactions)
        if support >= min_support:
            Lk[cand] = support
        else:
            rejected_count = rejected_count + 1
    #same things as like k =1 but this time inside of a loop
    print(f"\n the result for a k = {k}")
    print(f"\n rejected by apriori algorithm {apr_reject}")
    print(f"\n the total of candidate itemsets {len(candidate)}")

    for cand in candidate:
        print(f"\n the candidates are : {set(cand)}")

    print(f"\n the survived itemsets are {len(Lk)}")
    print(f"\n rejected by min support {rejected_count}")

    for itemsets, support in Lk.items():
            print(f'\n the most frequent itemsets are {set(itemsets)} with support {support:.4f}')

    #now i need to sort the survived itemsets
    for itemset, support in Lk.items():
        all_frequent[itemset] = support

    #when are we gonna break the loop? its when if len(Lk) == 0

    if len(Lk) == 0:
        break

    #preparing for  the next loops (eventually)

    lks_items = list(Lk.keys())
    next_candidates = set()
    n = len(lks_items) # n for next
    k = k + 1 # to count loops properly


    next_possible_candidates = set() #next candidate ones 
    for i in range(n):
        for j in range(i + 1, n):
            merge = lks_items[i].union(lks_items[j])
            if len(merge) == k:# just adds the merged sets that are of length k to the next_possible_candidates
                next_possible_candidates.add(merge)
    #trying to reject the next_possible_candidates that have subsets that are not in Lk, as wanted in apriori algorithm
    apr_reject = 0 # each loop i need to reset it 
    for cand in next_possible_candidates:
        missing_subset = 0 #count how many are not in Lk  
        for item in cand:
            subset = cand - {item}
            if subset not in Lk:
                missing_subset = missing_subset + 1

        if missing_subset == 0:
            next_candidates.add(cand) #if all subsets are in Lk then add it to the next_candidates
        else:
            apr_reject = apr_reject + 1#else add it to the apr_reject count to be able to print it later

    candidate = next_candidates

    if len(next_candidates) == 0 and apr_reject > 0:
        print(f"\n result for a k = {k}")
        print(f"\nrejected by apriori algorithm {apr_reject}")
        print(f"\n and the total of candidate itemsets are 0")

