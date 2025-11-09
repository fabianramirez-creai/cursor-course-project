import type {
  PaginatedResult,
  PaginationParams,
  Product,
  ProductCategory,
  ProductSummary
} from '@shared/types'

export interface ProductFilters extends PaginationParams {
  categories?: ReadonlyArray<ProductCategory>
  priceRange?: [number, number]
  minRating?: number
  inStockOnly?: boolean
}

export type ProductListResponse = PaginatedResult<ProductSummary>

export interface ProductApi {
  list: (filters?: ProductFilters) => Promise<ProductListResponse>
  getById: (productId: number) => Promise<Product>
}

