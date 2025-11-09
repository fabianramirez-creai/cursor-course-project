import type {
  Money,
  ProductImage,
  ProductSummary
} from '@shared/types'

const FALLBACK_PRODUCT_IMAGE =
  'https://via.placeholder.com/400x300/f0f0f0/1f2933?text=Product'

export const formatMoney = (value: Money): string =>
  value.formatted ??
  new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: value.currency,
    minimumFractionDigits: 2
  }).format(value.amount)

export const getPrimaryProductImage = (
  images: ProductSummary['images']
): ProductImage | undefined =>
  images.find((image) => image.isPrimary) ?? images[0]

export const resolveProductImageUrl = (
  images: ProductSummary['images']
): string => getPrimaryProductImage(images)?.url ?? FALLBACK_PRODUCT_IMAGE

export const getProductAltText = (
  product: Pick<ProductSummary, 'name' | 'images'>
): string =>
  getPrimaryProductImage(product.images)?.altText ?? `${product.name} image`

export const getFallbackProductImage = (): string => FALLBACK_PRODUCT_IMAGE

