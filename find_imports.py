import os

def search_files(directory, search_str):
    matches = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.py'):
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                        if search_str in f.read():
                            matches.append(os.path.join(root, file))
                except:
                    pass
    return matches

def main():
    site_packages = os.path.join('venv', 'Lib', 'site-packages')
    
    search_targets = [
        'class DocumentCompressorPipeline',
        'class EmbeddingsFilter',
        'class ContextualCompressionRetriever',
        'class EmbeddingsRedundantFilter',
        'class LongContextReorder'
    ]
    
    print("\n--- Searching for Classes ---")
    for target in search_targets:
        print(f"\nSearching for: {target}")
        results = search_files(site_packages, target)
        for res in results:
            print(f"Found in: {res}")

if __name__ == "__main__":
    main()
