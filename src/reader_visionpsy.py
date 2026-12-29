"""VisionPsy2 reader adapter — plugged in during the 11-17 Jan build window.

Model: qvac/VisionPsy2-850M (Hugging Face, image-text-to-text).
Official guidance: image before question, enable_thinking=False,
Transformers example on the model card; llama.cpp/vLLM examples in
github.com/tether-ai-research/qvac-visionpsy2.

STATUS (honest, 29 Dec 2026): NOT run yet. This dev VM has ~0.9 GiB RAM
available and no torch/transformers, so the 850M model cannot run here
without risking other lanes. In-window plan: quantized llama.cpp build
(or Transformers on a machine with enough RAM), same prompt below,
results recorded in RESULTS.md only from real runs.
"""
import json
import re

MODEL_ID = "qvac/VisionPsy2-850M"
PROMPT = (
    "Read this Indonesian warung receipt or price label photo. "
    "List every item as one line in exactly this format: "
    "NAME xQTY @ UNIT_PRICE_IDR (digits only, no thousand separators). "
    "If a price is unreadable, write @ 0 for that item. "
    "After the items, write one line: TOTAL <stated total digits only>. "
    "Do not invent items that are not visible."
)


def parse_model_text(text):
    """Parse VisionPsy2's text answer into the WarungLens record shape."""
    items, stated_total = [], None
    for line in text.splitlines():
        line = line.strip().strip("-*• ")
        m = re.match(r"TOTAL\s+(\d+)", line, re.I)
        if m:
            stated_total = int(m.group(1))
            continue
        m = re.match(r"(.+?)\s+x\s*(\d+)\s*@\s*(\d+)", line)
        if m:
            name, qty, price = m.group(1).strip(), int(m.group(2)), int(m.group(3))
            items.append({"name": name, "qty": qty, "unit_price": price,
                          "total": qty * price})
    return {"reader": f"visionpsy2 ({MODEL_ID})", "items": items,
            "grand_total": sum(i["total"] for i in items),
            "stated_total": stated_total, "raw_model_text": text}


def read_image(image_path):
    """Run VisionPsy2 on an image. Requires transformers+torch (in-window)."""
    try:
        import torch  # noqa: F401
        from transformers import AutoModelForImageTextToText, AutoProcessor
        from PIL import Image
    except ImportError as e:
        raise RuntimeError(
            "VisionPsy2 runtime not installed on this machine "
            f"({e.name}). Install transformers+torch or use the llama.cpp "
            "example from tether-ai-research/qvac-visionpsy2."
        ) from e
    processor = AutoProcessor.from_pretrained(MODEL_ID)
    model = AutoModelForImageTextToText.from_pretrained(MODEL_ID)
    image = Image.open(image_path).convert("RGB")
    messages = [{"role": "user", "content": [
        {"type": "image", "image": image},
        {"type": "text", "text": PROMPT},
    ]}]
    inputs = processor.apply_chat_template(
        messages, add_generation_prompt=True, tokenize=True,
        return_dict=True, return_tensors="pt")
    out = model.generate(**inputs, max_new_tokens=512)
    text = processor.batch_decode(out, skip_special_tokens=True)[0]
    return parse_model_text(text)


if __name__ == "__main__":
    import sys
    print(json.dumps(read_image(sys.argv[1]), indent=2, ensure_ascii=False))
