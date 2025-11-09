import React from 'react'
import type { ProductSummary } from '@shared/types'
import { Spin, Empty } from 'antd'
import { ProductCard } from '../ProductCard/ProductCard'
import styles from './ProductList.module.css'

export interface ProductListProps {
  products: ReadonlyArray<ProductSummary>
  isLoading?: boolean
  onAddToCart?: (productId: number) => void
  renderEmptyState?: React.ReactNode
}

export const ProductList: React.FC<ProductListProps> = ({
  products,
  isLoading = false,
  onAddToCart,
  renderEmptyState
}) => {
  if (isLoading) {
    return (
      <div className={styles.loading} data-testid="product-list-loading">
        <Spin size="large" />
      </div>
    )
  }

  if (products.length === 0) {
    return (
      <div className={styles.empty} data-testid="product-list-empty">
        {renderEmptyState ?? <Empty description="No products available" />}
      </div>
    )
  }

  return (
    <div className={styles.grid} data-testid="product-list">
      {products.map((product) => (
        <ProductCard
          key={product.id}
          product={product}
          onAddToCart={onAddToCart}
        />
      ))}
    </div>
  )
}

export default ProductList

