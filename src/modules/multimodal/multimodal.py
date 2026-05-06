"""Image analysis and generation using MiMo multimodal models."""

from pathlib import Path
from loguru import logger
from src.core.client import MiMoClient


class ImageAnalyzer:
    """
    Analyze images using MiMo's vision capabilities.
    
    Supports:
    - Image description and captioning
    - Object detection and counting
    - Text extraction (OCR)
    - Visual question answering
    """

    def __init__(self, client: MiMoClient, model: str = "mimo-v2.5-vision"):
        self.client = client
        self.model = model

    def describe(self, image_url: str, detail: str = "high") -> str:
        """Generate a detailed description of an image."""
        prompt = (
            f"Please provide a detailed description of this image "
            f"with {detail} detail. Include objects, colors, composition, "
            f"and any text visible."
        )
        response = self.client.multimodal.analyze_image(
            image_url=image_url,
            prompt=prompt,
            model=self.model,
        )
        return response.text

    def ask_about_image(self, image_url: str, question: str) -> str:
        """Ask a specific question about an image."""
        response = self.client.multimodal.analyze_image(
            image_url=image_url,
            prompt=question,
            model=self.model,
        )
        return response.text

    def extract_text(self, image_url: str) -> str:
        """Extract text from an image (OCR)."""
        response = self.client.multimodal.analyze_image(
            image_url=image_url,
            prompt="Please extract and transcribe all visible text from this image. "
                   "Preserve the original formatting and language.",
            model=self.model,
        )
        return response.text


class ImageGenerator:
    """
    Generate images using MiMo's image generation capabilities.
    """

    def __init__(self, client: MiMoClient, model: str = "mimo-v2.5-image"):
        self.client = client
        self.model = model

    def generate(self, prompt: str, size: str = "1024x1024", output_path: str | None = None) -> list[str]:
        """
        Generate an image from a text prompt.
        
        Args:
            prompt: Text description of the image to generate.
            size: Image size (e.g., "1024x1024", "1792x1024").
            output_path: Optional path to save generated images.
            
        Returns:
            List of generated image URLs.
        """
        result = self.client.multimodal.generate_image(
            prompt=prompt,
            size=size,
            model=self.model,
        )
        urls = [img["url"] for img in result.get("data", [])]

        if output_path and urls:
            self._download_images(urls, output_path)

        return urls

    def _download_images(self, urls: list[str], output_dir: str) -> None:
        """Download generated images to local directory."""
        import httpx
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        for i, url in enumerate(urls):
            try:
                response = httpx.get(url)
                file_path = output_path / f"generated_{i+1}.png"
                file_path.write_bytes(response.content)
                logger.info(f"Image saved: {file_path}")
            except Exception as e:
                logger.error(f"Failed to download image {i+1}: {e}")


class VisionAgent:
    """
    Advanced vision agent combining analysis and generation capabilities.
    Can reason about images and take actions based on visual understanding.
    """

    def __init__(
        self,
        client: MiMoClient,
        reasoning_model: str = "mimo-v2.5-reasoning",
        vision_model: str = "mimo-v2.5-vision",
    ):
        self.client = client
        self.analyzer = ImageAnalyzer(client, vision_model)
        self.generator = ImageGenerator(client)
        self.reasoning_model = reasoning_model

    def analyze_and_reason(self, image_url: str, task: str) -> str:
        """
        Analyze an image and perform reasoning on the visual content.
        
        Args:
            image_url: URL or path of the image.
            task: What to do with the image (e.g., "Count the number of people").
            
        Returns:
            Reasoning result.
        """
        description = self.analyzer.describe(image_url)
        prompt = (
            f"Based on the following image description:\n\n{description}\n\n"
            f"Task: {task}\n\n"
            f"Please provide a thorough analysis and answer."
        )
        response = self.client.chat.complete(
            messages=[{"role": "user", "content": prompt}],
            model=self.reasoning_model,
        )
        return response.text
