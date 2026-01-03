import heapq

def calculate_net_balance(transactions):

    balance_map = {}
    
    for debtor, creditor, amount in transactions:        
        balance_map[debtor] = balance_map.get(debtor, 0) - amount      
        balance_map[creditor] = balance_map.get(creditor, 0) + amount 
        
    return balance_map

def build_heaps(balance_map):

    debtors = []   
    creditors = [] 
    
    for person, amount in balance_map.items():
        if amount == 0:
            continue 
            
        if amount < 0:            
            heapq.heappush(debtors, (amount, person)) 
        else:
            heapq.heappush(creditors, (-amount, person))
            
    return debtors, creditors

def greedy_simplify(debtors, creditors):

    optimized_transactions = []
    
    while debtors and creditors:
        debt_val, debtor = heapq.heappop(debtors)
        credit_val_neg, creditor = heapq.heappop(creditors)
        
        credit_val = -credit_val_neg
        
        amount = min(-debt_val, credit_val)
        
        amount = round(amount, 2)
        
        optimized_transactions.append({
            "from_user": debtor,
            "to_user": creditor,
            "amount": amount
        })
        
        remaining_debt = debt_val + amount     
        remaining_credit = credit_val - amount 
        
        remaining_debt = round(remaining_debt, 2)
        remaining_credit = round(remaining_credit, 2)
        
        if remaining_debt < 0:
            heapq.heappush(debtors, (remaining_debt, debtor))
            
        if remaining_credit > 0:
            heapq.heappush(creditors, (-remaining_credit, creditor))
            
    return optimized_transactions

if __name__ == "__main__":

    raw_transactions = [
        ("A", "B", 1500.65), ("B", "C", 2000.00), ("C", "A", 1000.00),
        ("D", "A", 500.65), ("E", "D", 1200.00), ("B", "E", 500.35),
        ("F", "B", 300.00), ("A", "F", 100.00), ("D", "C", 700.00),
        ("E", "B", 200.15), ("F", "E", 400.00), ("C", "D", 300.50)
    ]
    
    print("1. Calculate Net Balance")
    balances = calculate_net_balance(raw_transactions)
    print("Net Balance:", balances)
    
    print("\n2. Build Heaps")
    debtor_heap, creditor_heap = build_heaps(balances)
    print(f"Debtors (Heap): {debtor_heap}")
    print(f"Creditors (Heap): {creditor_heap}")
    
    print("\n3. Final Result")
    final_result = greedy_simplify(debtor_heap, creditor_heap)
    
    for txn in final_result:
        print(txn)