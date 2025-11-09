import React, { useCallback, useMemo } from 'react'
import type { ProductSummary } from '@shared/types'
import { Button } from 'antd'
import { ShoppingCartOutlined } from '@ant-design/icons'
import {
  formatMoney,
  getFallbackProductImage,
  getProductAltText,
  resolveProductImageUrl
} from '../../utils/productHelpers'
import styles from './ProductCard.module.css'

export interface ProductCardProps {
  product: ProductSummary
  onAddToCart?: (productId: number) => void
  isAddingToCart?: boolean
  disabled?: boolean
}

const ProductCardComponent: React.FC<ProductCardProps> = ({
  product,
  onAddToCart,
  isAddingToCart = false,
  disabled = false
}) => {
  const imageUrl = useMemo(
    () => resolveProductImageUrl(product.images),
    [product.images]
  )

  const altText = useMemo(
    () => getProductAltText(product),
    [product]
  )

  const handleAddToCart = useCallback(() => {
    if (disabled || !onAddToCart) {
      return
    }

    onAddToCart(product.id)
  }, [disabled, onAddToCart, product.id])

  return (
    <article className={styles.card} data-testid="product-card">
      <div className={styles.imageWrapper}>
        <img
          src={imageUrl}
          alt={altText}
          loading="lazy"
          onError={(event) => {
            event.currentTarget.src = getFallbackProductImage()
          }}
        />
      </div>

      <div className={styles.content}>
        <h3 className={styles.title}>{product.name}</h3>

        {product.price && (
          <p className={styles.price}>{formatMoney(product.price)}</p>
        )}

        <Button
          type="primary"
          icon={<ShoppingCartOutlined />}
          block
          onClick={handleAddToCart}
          loading={isAddingToCart}
          disabled={disabled}
          aria-label={`Add ${product.name} to cart`}
        >
          Add to cart
        </Button>
      </div>
    </article>
  )
}

export const ProductCard = React.memo(ProductCardComponent)

ProductCard.displayName = 'ProductCard'

export default ProductCard

