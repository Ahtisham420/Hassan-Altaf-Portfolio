import requests
import logging

def get_books_by_keyword(keyword):
    """
    Get book recommendations from Gutendex API based on keyword
    """
    try:
        res = requests.get(f"https://gutendex.com/books?search={keyword}", timeout=10)
        
        if res.status_code == 200:
            data = res.json()
            books = data.get("results", [])
            
            formatted_books = []
            for book in books[:5]:  # Limit to 5 books
                try:
                    # Extract authors
                    authors = book.get("authors", [])
                    author_names = [author.get("name", "Unknown") for author in authors]
                    authors_str = ", ".join(author_names) if author_names else "Unknown"
                    
                    # Extract image URL
                    formats = book.get("formats", {})
                    image_url = formats.get("image/jpeg", "")
                    
                    # Extract title
                    title = book.get("title", "Unknown Title")
                    
                    formatted_books.append({
                        "authors": authors_str,
                        "image": image_url,
                        "title": title
                    })
                except Exception as e:
                    logging.error(f"Error formatting book: {e}")
                    continue
            
            return formatted_books
        else:
            logging.error(f"Gutendex API error: {res.status_code}")
            return []
            
    except requests.exceptions.RequestException as e:
        logging.error(f"Request error: {e}")
        return []
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return []
