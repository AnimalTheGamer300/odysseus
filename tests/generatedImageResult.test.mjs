import test from 'node:test';
import assert from 'node:assert/strict';
import { fetchedImageResult, generatedImageResult } from '../static/js/generatedImageResult.js';

test('restores successful legacy images from saved tool output', () => {
  const image = { image_url: '/api/generated-image/test.png', image_model: 'openai/gpt-5-image' };
  assert.deepEqual(generatedImageResult({ tool: 'generate_image', exit_code: 0, output: JSON.stringify(image) }), image);
  assert.equal(generatedImageResult({ tool: 'generate_image', error: true, output: JSON.stringify(image) }), null);
  assert.equal(generatedImageResult({ tool: 'web_fetch', output: JSON.stringify(image) }), null);
  assert.equal(generatedImageResult({ tool: 'generate_image', output: 'invalid' }), null);
});

test('uses persisted image metadata for new turns', () => {
  const event = { tool: 'generate_image', image_url: '/api/generated-image/test.png', exit_code: 0 };
  assert.equal(generatedImageResult(event), event);
});

test('fetch_image vision data is not standalone generated artwork', () => {
  const event = { tool: 'fetch_image', image_url: 'data:image/png;base64,iVBORw0KGgo=', exit_code: 0 };
  assert.equal(generatedImageResult(event), null);
  assert.equal(generatedImageResult({ ...event, output: JSON.stringify({ image_url: event.image_url }) }), null);
  assert.equal(fetchedImageResult(event), event);
  assert.equal(fetchedImageResult({ tool: 'generate_image', image_url: event.image_url }), null);
  assert.equal(fetchedImageResult({ ...event, exit_code: 1 }), null);
});

test('fetch_image accepts its vision-only field without promoting it to artwork', () => {
  const event = { tool: 'fetch_image', image_data_url: 'data:image/png;base64,iVBORw0KGgo=', exit_code: 0 };
  assert.equal(fetchedImageResult(event).image_url, event.image_data_url);
  assert.equal(generatedImageResult(event), null);
});
