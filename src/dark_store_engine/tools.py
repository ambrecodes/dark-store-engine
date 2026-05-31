import urllib.parse
from crewai.tools import tool

@tool("Generate Product Image")
def generate_product_image(art_prompt: str) -> str:
    """
    Sends a highly detailed product description to a free, zero-auth 
    image generation cluster and returns a working image link.
    """
    print(f"\n[Tool Execution] Directing prompt to Free Pollinations FLUX Cluster...")
    
    # Clean the prompt text so it is safe to use in a web URL
    encoded_prompt = urllib.parse.quote(art_prompt)
    
    # Build the free programmatic endpoint URL using FLUX
    image_url = f"https://image.pollinations.ai/p/{encoded_prompt}?width=1024&height=1024&nologo=true&seed=42"
    
    print(f"[Tool Success] Image routing established: {image_url}\n")
    return image_url