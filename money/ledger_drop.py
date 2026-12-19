"""The Lost ₹500 Note: Raju buys mangoes worth ₹300 from Kuttan on credit. That night Kuttan drops a ₹500 note
on the road; Raju finds it. Next morning Raju pays his debt with that same note and Kuttan gives ₹200 change.
How much did Kuttan lose in all? Every rupee and mango tracked per person."""
MANGO = 300
led = {'Kuttan': {'cash': 1000, 'mango': 1, 'credit': 0}, 'Raju': {'cash': 0, 'mango': 0, 'credit': 0}, 'road': {'cash': 0}}
start = {p: d['cash'] + d.get('mango', 0)*MANGO + d.get('credit', 0) for p, d in led.items()}
def mv(a, b, amt): led[a]['cash'] -= amt; led[b]['cash'] += amt
led['Kuttan']['mango'] -= 1; led['Raju']['mango'] += 1          # mangoes on credit
led['Kuttan']['credit'] += 300; led['Raju']['credit'] -= 300     # Raju owes 300
mv('Kuttan', 'road', 500)                                       # note dropped
mv('road', 'Raju', 500)                                         # Raju picks it up
mv('Raju', 'Kuttan', 500)                                       # pays with it
led['Kuttan']['credit'] -= 300; led['Raju']['credit'] += 300     # debt cleared
mv('Kuttan', 'Raju', 200)                                       # change
end = {p: d['cash'] + d.get('mango', 0)*MANGO + d.get('credit', 0) for p, d in led.items()}
print(led); print({p: end[p]-start[p] for p in led})
assert sum(d['cash'] for d in led.values()) == 1000 and led['Kuttan']['credit'] == 0 and led['Raju']['credit'] == 0
assert start['Kuttan'] - end['Kuttan'] == 500 and end['Raju'] - start['Raju'] == 500
print('ANSWER: Kuttan lost ₹500 (mangoes ₹300 + ₹200 change; his own note came back)')
