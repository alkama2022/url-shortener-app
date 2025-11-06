    
# from rich.console import Console
# console = Console()

# console.print(f"[bold green]Name:[/] Aliyu | [cyan]Age:[/] 25 | [yellow]Score:[/] 95.68")
desciption_List = []

desciption_List.append(["desciption","category",{"expense_type" : "amount"}])
desciption_List.append(["desciption","category",{"come" : "go"}])
desciption_List.append(["desciption","category",{"yes" : "no"}])

bo = []

for i in range(len(desciption_List)):
   money = desciption_List[i][2]
   bo.append(list(money.keys()))
   print(money[bo[i][0]])

print(bo)
# print(bo[0])
# print(bo[1][0])
# print(bo[2])

