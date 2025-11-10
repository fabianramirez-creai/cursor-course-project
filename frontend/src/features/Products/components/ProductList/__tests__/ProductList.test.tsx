import '@testing-library/jest-dom'
import { render, screen } from '@testing-library/react'
import { describe, it, expect, vi } from 'vitest'
import type { ProductSummary } from '@shared/types'
import { ProductList } from '../ProductList'

const makeProduct = (overrides: Partial<ProductSummary> = {}): ProductSummary => ({
  id: overrides.id ?? Math.floor(Math.random() * 1000),
  slug: overrides.slug ?? 'product-slug',
  name: overrides.name ?? 'Sample Product',
  category: overrides.category ?? 'Electronics',
  price: overrides.price ?? {
    amount: 49.99,
    currency: 'USD'
  },
  images:
    overrides.images ??
    [
      {
        url: 'https://via.placeholder.com/400x300/2563eb/ffffff?text=Sample',
        altText: 'Sample Product',
        isPrimary: true
      }
    ],
  rating:
    overrides.rating ??
    {
      average: 4.2,
      count: 10
    }
})

describe('ProductList', () => {
  it('renders loading state', () => {
    render(<ProductList products={[]} isLoading />)

    expect(screen.getByTestId('product-list-loading')).toBeInTheDocument()
  })

  it('renders empty state when there are no products', () => {
    render(<ProductList products={[]} />)

    expect(screen.getByTestId('product-list-empty')).toBeInTheDocument()
  })

  it('renders product cards', () => {
    const products = [makeProduct({ id: 1, name: 'Product A' }), makeProduct({ id: 2, name: 'Product B' })]

    render(<ProductList products={products} />)

    expect(screen.getByText('Product A')).toBeVisible()
    expect(screen.getByText('Product B')).toBeVisible()
  })

  it('passes add to cart handler to ProductCard', () => {
    const handleAddToCart = vi.fn()
    const products = [makeProduct({ id: 1, name: 'Product A' })]

    render(<ProductList products={products} onAddToCart={handleAddToCart} />)

    screen.getByRole('button', { name: /add to cart/i }).click()

    expect(handleAddToCart).toHaveBeenCalledWith(1)
  })
})

