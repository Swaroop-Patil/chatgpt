import { describe, expect, it } from 'vitest';

describe('App foundation', () => {
  it('keeps the test harness active', () => {
    expect('DocuForge AI').toContain('DocuForge');
  });
});
