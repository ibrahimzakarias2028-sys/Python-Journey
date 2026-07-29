#failsafe-file-reader
    
the_file = None
the_tries = 5

while the_tries > 0:
    try:
        print("-"*60)
        print(f"You have {the_tries} tries left")
        print(r"Enter the file name with absolute path to open (ex: D:\Python\Files\yourfile.extension)")
        user_file = input("File Name => : ").strip()
        
        the_file = open(user_file, 'r') 
        print(the_file.read())   
        break    
        
    except FileNotFoundError:
        print("File not found, please enter a valid name")
        the_tries -= 1
        
    except Exception as e:
        print(f"Error Happens: {e}")
        the_tries -= 1  
        
    finally:
        if the_file is not None:
            if not the_file.closed:
                the_file.close()
                print("The File Closed.")

else:
    print("All Tries Are Done")