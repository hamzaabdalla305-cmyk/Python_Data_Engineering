entry_log = "  ###ID-5520:NAME-mohammed_ahmed:CITY-khartoum:PLAN-premium###  "
nweentry_log = entry_log.strip(" #").upper().replace("_","-").split(":")
print(nweentry_log)
new_entry_log = nweentry_log[1:3]
print(new_entry_log)

print(new_entry_log[0].title())
new_entry_log.append("2026-12-31")
print(new_entry_log)
print(nweentry_log [0])

match= nweentry_log[0].replace("ID-","")
math=int(match)*2+100
print(math)
print(f"User:{new_entry_log[0]} Location: {new_entry_log[1][5:13]} data in system :{new_entry_log[2]}")
final_user_data= (new_entry_log[0],new_entry_log[1],new_entry_log[2])
print(final_user_data)