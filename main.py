from pokemon import create_app

app = create_app()

if __name__ == '__main__':
    
    print("\n" + "="*50)
    print("      POKEMON GO 2026 - SERVER STARTED")
    print("="*50)
    print("1. ลิงก์หน้าแรก (Home):     http://127.0.0.1:5000/")
    print("2. ลิงก์หน้าจัดการ (Admin): http://127.0.0.1:5000/pokemons/")
    print("="*50 + "\n")
    
    
    app.run(host='127.0.0.1', port=5000, debug=True)
