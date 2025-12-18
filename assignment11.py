def provision_server(clients_db, server_tiers, client_name, tier, months):
    if client_name not in clients_db:
       raise KeyError ("Client unknown")
    if tier not in server_tiers:
       raise KeyError ("Tier does not exist")
    if not isinstance(months, int) or months < 1:
       raise ValueError ("Contract length invalid")
    
    monthly_cost = server_tiers[tier]["cost"]
    total_cost = months * monthly_cost
    if months >= 12:
       total_cost = total_cost - server_tiers[tier]["discount"]
    client_budget = clients_db[client_name]["budget"]
    if client_budget < total_cost:
       raise ValueError ("Budget exceeded")
    clients_db[client_name]["budget"] = clients_db[client_name]["budget"] - total_cost
    return total_cost

def run_provisioning(clients_db, server_tiers, request_list):
    total_contract_value = 0.0
    error_count = 0
    
    for request in request_list:
        client_name, tier, months = request
        try:
            cost = provision_server(clients_db, server_tiers, client_name, tier, months)
            total_contract_value += cost
        except KeyError as e:
            print(f"Provisioning Failed: {e}")
            error_count += 1
        except ValueError as e:
            print(f"Provisioning Failed: {e}")
            error_count += 1
        except Exception as e:
            print(f"Provisioning Failed: {e}")
            error_count += 1
    
    return {'contract_value': total_contract_value, 'errors_logged': error_count}


tiers = {
    "Basic": {"cost": 10.0, "discount": 10.0},
    "Pro":   {"cost": 50.0, "discount": 50.0}
}

clients = {
    "StartupCo": {"budget": 200.0},
    "MegaCorp":  {"budget": 1000.0}
}

requests = [
    ("StartupCo", "Basic", 12),
    ("StartupCo", "Pro", 5),
    ("MegaCorp", "Ultra", 1),
    ("GhostLLC", "Basic", 1),
    ("MegaCorp", "Pro", 0.5)
]

result = run_provisioning(clients, tiers, requests)
print(result)