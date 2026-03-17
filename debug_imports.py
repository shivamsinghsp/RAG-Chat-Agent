import os

def find_class_in_package(package_path, class_name, package_name):
    matches = []
    for root, dirs, files in os.walk(package_path):
        for file in files:
            if file.endswith('.py'):
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                        if f'class {class_name}' in f.read():
                            rel_path = os.path.relpath(os.path.join(root, file), package_path)
                            module_path = package_name + '.' + rel_path.replace(os.path.sep, '.').replace('.py', '')
                            if module_path.endswith('.__init__'):
                                module_path = module_path[:-9]
                            matches.append(module_path)
                except:
                    pass
    return matches

def test_import(stmt):
    try:
        exec(stmt)
        return True
    except:
        return False

site_packages = os.path.join('venv', 'Lib', 'site-packages')
lc_comm_path = os.path.join(site_packages, 'langchain_community')

cohere_matches = find_class_in_package(lc_comm_path, 'CohereRerank', 'langchain_community')
print(f"Candidates for CohereRerank: {cohere_matches}")

for m in cohere_matches:
    stmt = f"from {m} import CohereRerank"
    if test_import(stmt):
        print(f"SUCCESS: {stmt}")
    else:
        # Maybe it's not directly in the module but in an __init__?
        # Try parent module
        parent = '.'.join(m.split('.')[:-1])
        stmt2 = f"from {parent} import CohereRerank"
        if test_import(stmt2):
            print(f"SUCCESS: {stmt2}")

# Also check CharacterTextSplitter
ts_path = os.path.join(site_packages, 'langchain_text_splitters')
if os.path.exists(ts_path):
    print("langchain_text_splitters directory exists")
    stmt = "from langchain_text_splitters import CharacterTextSplitter"
    if test_import(stmt):
        print(f"SUCCESS: {stmt}")
else:
    print("langchain_text_splitters NOT FOUND in site-packages")
    # Search for it elsewhere
    lc_path = os.path.join(site_packages, 'langchain')
    ts_matches = find_class_in_package(lc_path, 'CharacterTextSplitter', 'langchain')
    print(f"Candidates for CharacterTextSplitter in langchain: {ts_matches}")
    for m in ts_matches:
        stmt = f"from {m} import CharacterTextSplitter"
        if test_import(stmt):
            print(f"SUCCESS: {stmt}")
