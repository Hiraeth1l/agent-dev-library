---
name: "product-photo-studio"
description: "Turn badly taken product photos into studio-grade, store-ready images (clean cutout, white or styled background, relit, shadowed, upscaled, web-exported) without changing the product. Use for product photos, packshots, catalogue or store images, background removal, product image prompts for ChatGPT/gpt-image or Gemini, or checking AI-edited product images."
---

# Product photo studio

Claude can't paint pixels itself. It plans the edit, writes the image-model prompts, drives the tools below, and checks every result. The tools are in the Agent Dev Library's `14 Product Images` folder (search `VAULT_INDEX.md` for `14 Product Images`; fetch a repo with `python tools/library.py restore --filter "<owner/repo>"`).

## The one rule
The product must stay the real product: same shape, label text, logo, colours and proportions. Image models (gpt-image, Gemini, FLUX, Qwen-Image) redraw what they're shown, so they quietly change label text, logos, caps and colours. Use them for **backgrounds, scenes, light and shadow around the real product pixels**, never to redraw the product. Reject any output where the product changed.

## Pipeline (pick the steps the photo needs)
1. **Assess**: lighting, blur, reflections, clutter, resolution. If the photo is too blurry or too small, say so: no tool fixes a missing label.
2. **Cut out** the product: rembg (`14 Product Images/Background Removal/danielgatis - rembg`; pick its BiRefNet model for fine edges). Remove the backdrop and any mirror reflection under the product; keep everything else in frame (swirls, swatches, printed logos). A defect is surviving background or eaten product (white items lost on white, comb teeth merged, bristles smoothed).
3. **Clean**: remove dust, stickers or price tags with the LaMa model through ComfyUI (`14 Product Images/Cleanup & Upscaling/Acly - comfyui-inpaint-nodes`; mask only the blemish).
4. **Place**: either pure white (#FFFFFF) for marketplaces, or a generated scene. For scenes, send the cutout to gpt-image or Gemini as an edit with "keep the product exactly as provided", or relight with IC-Light so the product's lighting matches the new background. For many products in one look, use a ComfyUI workflow so every image gets the same light and angle.
5. **Shadow**: a soft contact shadow under the product (libcom shadow generation, IC-Light, or a drawn shadow layer). Floating products look fake.
6. **Upscale** only if needed: Upscayl (runs the Real-ESRGAN models on Vulkan, so it works on AMD GPUs). Check that text stayed sharp and wasn't invented.
7. **Export** with sharp: square canvas, product filling about 85% of the frame, sRGB, 2048 x 2048 for Shopify-style stores (at least 1600 px on the long side so zoom works), WebP or AVIF for the site plus a JPEG fallback, white background for marketplace main images.

## Prompts for ChatGPT image gen / gpt-image / Gemini
Always attach the cutout or original photo and say what must not change:
> Edit this product photo into a professional studio packshot. Keep the product exactly as provided: same shape, label text, logo, colours and proportions; do not redraw or retouch the product. Replace the background with seamless pure white (#FFFFFF). Soft, even studio lighting from the front-left, a gentle natural contact shadow under the product, no reflections, no props. Square 1:1, product centred and filling about 85% of the frame.

For lifestyle shots, swap the background sentence for the scene (for example "on a light oak bathroom shelf beside a folded white towel, soft morning window light from the left, shallow depth of field"), and keep the "keep the product exactly" sentence.

## Using ChatGPT or Codex image gen well
- In the ChatGPT app, put `CHATGPT-PROJECT-INSTRUCTIONS.md` (next to this file) into a ChatGPT Project's instructions, then upload photos into chats inside that Project. Every image then follows the same rules without re-pasting.
- In Codex, use the built-in image tool (OpenAI's `imagegen` skill, in the library at `01 AI Skills & Agents/Official Vendors/openai - skills/skills/.system/imagegen`) with the same rules: always pass the original photo as the edit input, never generate the product from text.
- Approve one result as the **style reference** and attach it with every new photo ("match this reference's light, shadow and framing"). That's what keeps a big batch consistent.
- One product per request. Save outputs as `<sku>-studio.png` beside the original, never overwrite it.
- Redo, don't patch: if the label changed, ask again from the original photo with "the label text changed; keep it exactly as in the original", not from the bad result.

## QA before calling it done
- Compare with the original at 100%: label text letter for letter, logo, colours, cap and shape. Any change means reject.
- Edges: no halo, no leftover background, no missing parts.
- Light and shadow direction match between product and background.
- Size, format and background meet the target store's rules.

## Cost
Paid image APIs (gpt-image, Gemini, FLUX via fal or Replicate) cost money per image: say so and get an OK before batch runs.
