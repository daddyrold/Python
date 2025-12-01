# Data Structure
import random

# Random Code Generator using Keywords
class RandomCodeGenerator:
    """Generate random code/content based on keywords"""
    
    def __init__(self):
        # Predefined keyword pools
        self.keywords = {
            'fruits': ["Apple", "Orange", "Grapes", "Banana", "Mango", "Strawberry"],
            'colors': ["Red", "Blue", "Green", "Yellow", "Purple", "Orange"],
            'animals': ["Dog", "Cat", "Bird", "Lion", "Tiger", "Elephant"],
            'verbs': ["run", "jump", "swim", "fly", "walk", "climb"],
            'numbers': list(range(1, 101))
        }
    
    def get_random_by_keyword(self, keyword):
        """Get a random item based on keyword"""
        keyword_lower = keyword.lower()
        
        # Check if keyword exists in our pools
        if keyword_lower in self.keywords:
            return random.choice(self.keywords[keyword_lower])
        else:
            return f"Keyword '{keyword}' not found"
    
    def generate_random_sentence(self, keywords_list):
        """Generate a random sentence using multiple keywords"""
        sentence_parts = []
        for keyword in keywords_list:
            item = self.get_random_by_keyword(keyword)
            sentence_parts.append(str(item))
        return " ".join(sentence_parts)
    
    def generate_random_password(self, length=8, use_keywords=True):
        """Generate a random password optionally using keywords"""
        if use_keywords:
            # Combine all keyword pools for password generation
            all_items = []
            for pool in self.keywords.values():
                all_items.extend([str(item) for item in pool])
            password = random.choices(all_items, k=length//2)
            return ''.join(password)
        else:
            # Traditional random password
            import string
            characters = string.ascii_letters + string.digits + string.punctuation
            return ''.join(random.choices(characters, k=length))
    
    def add_keyword_pool(self, keyword, items):
        """Add a new keyword pool"""
        self.keywords[keyword.lower()] = items
        return f"Added '{keyword}' pool with {len(items)} items"
    
    def get_random_mixed(self, count=3):
        """Get random items from different keyword pools"""
        selected_pools = random.sample(list(self.keywords.keys()), 
                                      min(count, len(self.keywords)))
        result = {}
        for pool in selected_pools:
            result[pool] = random.choice(self.keywords[pool])
        return result


# Example usage
if __name__ == "__main__":
    # Create generator instance
    generator = RandomCodeGenerator()
    
    print("=== Random Code Generator using Keywords ===\n")
    
    # Get random fruit
    fruits = ["Apple", "Orange", "Grapes"]
    random_fruit = random.choice(fruits)
    print(f"1. Random fruit from list: {random_fruit}")
    
    # Using the generator class
    print(f"\n2. Random fruit by keyword: {generator.get_random_by_keyword('fruits')}")
    print(f"3. Random color by keyword: {generator.get_random_by_keyword('colors')}")
    print(f"4. Random animal by keyword: {generator.get_random_by_keyword('animals')}")
    
    # Generate random sentence
    sentence = generator.generate_random_sentence(['colors', 'animals', 'verbs'])
    print(f"\n5. Random sentence: {sentence}")
    
    # Generate random password
    password = generator.generate_random_password(length=12, use_keywords=True)
    print(f"\n6. Random password (keyword-based): {password}")
    
    # Get mixed random items
    mixed = generator.get_random_mixed(count=3)
    print(f"\n7. Random mixed items: {mixed}")
    
    # Add custom keyword pool
    generator.add_keyword_pool('programming', ['Python', 'JavaScript', 'Java', 'C++'])
    print(f"\n8. Random programming language: {generator.get_random_by_keyword('programming')}")
