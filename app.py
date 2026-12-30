from datetime import date
appointments=[]
def book():
    print('Available doctors: Dr Rao (General), Dr Khan (Dental), Dr Mehta (Eye)')
    name=input('Patient name: ').strip(); doctor=input('Doctor name: ').strip(); day=input('Date (YYYY-MM-DD): ').strip()
    try: date.fromisoformat(day)
    except ValueError: print('Invalid date.'); return
    if name and doctor: appointments.append({'patient':name,'doctor':doctor,'date':day}); print('Appointment booked.')
    else: print('Name and doctor are required.')
def show():
    if not appointments: print('No appointments yet.'); return
    for i,a in enumerate(appointments,1): print(i,a)
while True:
    print('\\n1. Book appointment  2. View appointments  3. Exit')
    choice=input('Choose: ')
    if choice=='1': book()
    elif choice=='2': show()
    elif choice=='3': break
    else: print('Choose 1, 2 or 3.')