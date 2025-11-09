import apiClient from '@shared/services/apiClient'
import type { Product } from '@shared/types'
import type {
  ProductListResponse,
  ProductFilters
} from '../types/product.types'

const BASE_PATH = '/products'

export const productsApi = {
  async list(filters?: ProductFilters): Promise<ProductListResponse> {
    return apiClient.get<ProductListResponse>(BASE_PATH, {
      params: filters
    })
  },

  async getById(productId: number): Promise<Product> {
    return apiClient.get<Product>(`${BASE_PATH}/${productId}`)
  }
}

export default productsApi

