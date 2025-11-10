import '@testing-library/jest-dom'
import { render, screen, fireEvent } from '@testing-library/react'
import { describe, it, expect, vi } from 'vitest'
import type { ProductSummary } from '@shared/types'
import { ProductCard } from '../ProductCard'

const mockProduct: ProductSummary = {
  id: 1,
  slug: 'mock-product',
  name: 'Mock Product',
  category: 'Electronics',
  price: {
    amount: 199.99,
    currency: 'USD'
  },
  images: [
    {
      url: 'https://via.placeholder.com/400x300/2563eb/ffffff?text=Mock',
      altText: 'Mock Product',
      isPrimary: true
    }
  ],
  rating: {
    average: 4.5,
    count: 24
  }
}

describe('ProductCard', () => {
  it('renders product details', () => {
    render(<ProductCard product={mockProduct} />)

    expect(screen.getByRole('heading', { name: /mock product/i })).toBeVisible()
    expect(screen.getByText('$199.99')).toBeVisible()
  })

  it('handles add to cart interaction', () => {
    const handleAddToCart = vi.fn()

    render(
      <ProductCard product={mockProduct} onAddToCart={handleAddToCart} />
    )

    fireEvent.click(screen.getByRole('button', { name: /add to cart/i }))

    expect(handleAddToCart).toHaveBeenCalledWith(mockProduct.id)
  })

  it('disables add to cart button when disabled', () => {
    const handleAddToCart = vi.fn()

    render(
      <ProductCard
        product={mockProduct}
        onAddToCart={handleAddToCart}
        disabled
      />
    )

    const button = screen.getByRole('button', { name: /add to cart/i })
    expect(button).toBeDisabled()

    fireEvent.click(button)
    expect(handleAddToCart).not.toHaveBeenCalled()
  })
})

