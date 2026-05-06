"""
Multimodal Demo
===============

Demonstrates image analysis and generation using
Xiaomi MiMo V2.5 vision and image generation models.

Usage:
    export MIMO_API_KEY="your-api-key"
    python examples/multimodal_demo.py
"""

from src import MiMoClient
from src.modules.multimodal import ImageAnalyzer, ImageGenerator


def main():
    client = MiMoClient()
    analyzer = ImageAnalyzer(client)
    generator = ImageGenerator(client)

    # ---- Analyze an image ----
    print("=== Image Analysis ===")
    image_url = "https://example.com/sample-image.jpg"
    try:
        description = analyzer.describe(image_url)
        print(f"Description: {description}\n")
    except Exception as e:
        print(f"Image analysis requires a valid image URL. Error: {e}")
        print("Tip: Use a publicly accessible image URL for testing.\n")

    # ---- Ask about an image ----
    print("=== Visual Question Answering ===")
    try:
        answer = analyzer.ask_about_image(
            image_url,
            "What colors dominate this image?",
        )
        print(f"Answer: {answer}\n")
    except Exception as e:
        print(f"Skipping VQA (requires valid image).\n")

    # ---- Generate an image ----
    print("=== Image Generation ===")
    try:
        urls = generator.generate(
            prompt="A futuristic city with neon lights, digital art style",
            size="1024x1024",
            output_path="./output",
        )
        print(f"Generated images: {urls}\n")
    except Exception as e:
        print(f"Image generation requires MiMo API access. Error: {e}\n")

    client.close()


if __name__ == "__main__":
    main()
