import requests
import os
import hashlib
from urllib.parse import urlparse
import mimetypes

def create_directory(directory_name):
    """Create directory with Ubuntu spirit of community organization"""
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"📁 Community directory '{directory_name}' is ready")
        return True
    except OSError as e:
        print(f"❌ Respectful error: Could not create directory - {e}")
        return False

def is_valid_image_url(url):
    """Check if URL is potentially safe and points to an image"""

    parsed = urlparse(url)
    if not parsed.scheme in ('http', 'https'):
        return False, "URL must use HTTP or HTTPS protocol"
    
    if not parsed.netloc:
        return False, "Invalid URL format"
    
    return True, "URL appears valid"

def get_filename_from_url(url, content_type=None):
    """Extract or generate filename with community consideration"""
    parsed_url = urlparse(url)
    path = parsed_url.path
    
    # Try to extract filename from URL
    if path and '/' in path:
        filename = os.path.basename(path)
        if filename and '.' in filename:
            return filename
    

    if content_type and content_type.startswith('image/'):
        extension = content_type.split('/')[1]
        if extension in ['jpeg', 'jpg', 'png', 'gif', 'bmp', 'webp']:
            return f"community_image.{extension}"
    
  
    url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
    return f"shared_image_{url_hash}.jpg"

def is_duplicate_image(content, directory="Fetched_Images"):
    """Check if image already exists to avoid duplicates (community efficiency)"""
    if not os.path.exists(directory):
        return False
    
    # Create hash of new content
    new_hash = hashlib.md5(content).hexdigest()
    
    # Check against existing files
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            try:
                with open(filepath, 'rb') as f:
                    existing_content = f.read()
                    existing_hash = hashlib.md5(existing_content).hexdigest()
                    if existing_hash == new_hash:
                        return True
            except IOError:
                continue
    
    return False

def validate_http_headers(response):
    """Respectfully validate HTTP headers before processing"""
    headers = response.headers
    
    # Check content type is an image
    content_type = headers.get('content-type', '').lower()
    if not content_type.startswith('image/'):
        return False, f"Content type '{content_type}' is not an image"
    
    content_length = headers.get('content-length')
    if content_length:
        size_mb = int(content_length) / (1024 * 1024)
        if size_mb > 10:  # 10MB limit
            return False, f"Image too large ({size_mb:.1f}MB). Respect community resources."
    
    # Check for successful status
    if response.status_code != 200:
        return False, f"HTTP status {response.status_code}"
    
    return True, "Headers validated successfully"

def download_single_image(url, directory="Fetched_Images"):
    """Download single image with Ubuntu principles"""
    print(f"\n🌐 Connecting to community at: {url}")
    
    # Validate URL
    is_valid, message = is_valid_image_url(url)
    if not is_valid:
        print(f"❌ Respectful validation: {message}")
        return False
    
    try:
        # Make respectful request with appropriate headers
        headers = {
            'User-Agent': 'UbuntuImageFetcher/1.0 (Community Image Collection Tool)'
        }
        
        print("🤝 Respectfully requesting resource...")
        response = requests.get(url, headers=headers, timeout=15, stream=True)
        
        # Validate HTTP headers
        is_valid, message = validate_http_headers(response)
        if not is_valid:
            print(f"❌ Respectful header validation: {message}")
            return False
        
      
        content = response.content
        
        # Check for duplicates
        if is_duplicate_image(content, directory):
            print("🔍 Image already exists in community collection (duplicate avoided)")
            return True
        
       
        content_type = response.headers.get('content-type', '')
        filename = get_filename_from_url(url, content_type)
        filepath = os.path.join(directory, filename)
        
        counter = 1
        base_name, extension = os.path.splitext(filename)
        while os.path.exists(filepath):
            filename = f"{base_name}_{counter}{extension}"
            filepath = os.path.join(directory, filename)
            counter += 1
        
        # Save with community appreciation
        with open(filepath, 'wb') as file:
            file.write(content)
        
        # Get file size for community information
        file_size = len(content) / (1024 * 1024)  # MB
        print(f"✅ Success! '{filename}' joined our community ({file_size:.1f}MB)")
        print(f"📦 Location: {os.path.abspath(filepath)}")
        return True
        
    except requests.exceptions.Timeout:
        print("⏰ Respectful timeout: Connection took too long")
    except requests.exceptions.RequestException as e:
        print(f"❌ Respectful connection error: {e}")
    except Exception as e:
        print(f"❌ Unexpected community error: {e}")
    
    return False

def download_multiple_images(urls, directory="Fetched_Images"):
    """Download multiple images with community efficiency"""
    if not urls:
        print("🤔 No URLs provided for community sharing")
        return
    
    success_count = 0
    total_count = len(urls)
    
    print(f"\n👥 Processing {total_count} community resources...")
    
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{total_count}] ", end="")
        if download_single_image(url.strip(), directory):
            success_count += 1
    
    print(f"\n{'='*50}")
    print(f"🌍 Community harvest complete!")
    print(f"✅ Successful: {success_count}/{total_count}")
    print(f"🤝 Thank you for strengthening our collective resources")
    print(f"{'='*50}")

def main():
    """Main function embracing Ubuntu philosophy"""
    print("=" * 60)
    print("🤖 Ubuntu Image Fetcher: I am because we are")
    print("=" * 60)
    print("🌍 Connecting our community to the global web...")
    print("📸 Respectfully fetching shared images...")
    print("💾 Organizing for collective appreciation...")
    print("=" * 60)
    
    # Create community directory
    if not create_directory("Fetched_Images"):
        return
    
    while True:
        try:
            user_input = input("\n🌐 Share image URL(s) (comma-separated) or 'exit': ").strip()
            
            if user_input.lower() in ['exit', 'quit', '']:
                print("\n👋 Thank you for participating in our community!")
                print("🤝 Remember: We are stronger together")
                break
            
            # Split multiple URLs
            urls = [url.strip() for url in user_input.split(',') if url.strip()]
            
            if len(urls) == 1:
                download_single_image(urls[0])
            else:
                download_multiple_images(urls)
                
        except KeyboardInterrupt:
            print("\n\n🕊️ Peaceful exit initiated by community member")
            print("✨ Thank you for sharing in the Ubuntu spirit!")
            break
        except Exception as e:
            print(f"❌ Unexpected community error: {e}")

if __name__ == "__main__":
    main()
