import { describe, expect, it } from 'vitest'
import { greet } from '../../src/domain/greeting'

describe('greet', () => {
  it('returns the greeting when the name is provided', () => {
    expect(greet('kernlab')).toBe('hello, kernlab')
  })
})
