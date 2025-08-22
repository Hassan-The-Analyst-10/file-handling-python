def read_file(filename):
    with open(filename, "r") as f:
        content = f.read()
    return content

def modify_content(text):
    
    modified = text.upper()
    return modified

def write_file(filename, content):
    with open(filename, "w") as f:
        f.write(content)

def main():
    input_file = input("Enter the name of the file to read: ")
    output_file = "output.txt"

    try:
       
        text = read_file(input_file)

      
        modified = modify_content(text)

    
        write_file(output_file, modified)

    
        print(f"✅ File processed successfully! Saved as '{output_file}'.")

    except FileNotFoundError:
        print(f"❌ Error: '{input_file}' not found.")

main()
