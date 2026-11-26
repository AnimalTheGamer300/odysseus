// Older saved turns kept image fields only inside the tool's JSON output.
function successfulImageEvent(event) {
  return event && !event.error && (event.exit_code == null || event.exit_code === 0);
}

export function generatedImageResult(event) {
  if (!successfulImageEvent(event) || !['generate_image', 'edit_image'].includes(event.tool)) return null;
  if (event.image_url) return event;
  if (typeof event.output !== 'string') return null;
  try {
    const result = JSON.parse(event.output);
    if (result.error || !result.image_url || typeof result.image_url !== 'string') return null;
    return result;
  } catch {
    return null;
  }
}

// fetch_image returns pixels for the model's next vision round. They belong in
// its folded tool card, not in the standalone generated-artwork stream/bubbles.
export function fetchedImageResult(event) {
  if (!successfulImageEvent(event) || event.tool !== 'fetch_image') return null;
  if (typeof event.image_url === 'string' && event.image_url) return event;
  if (typeof event.image_data_url === 'string' && event.image_data_url) {
    return { ...event, image_url: event.image_data_url };
  }
  return null;
}
