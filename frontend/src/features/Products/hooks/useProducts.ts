import { useCallback, useEffect, useMemo, useState } from 'react'
import type { ApiError } from '@shared/types'
import { productsApi } from '../services/productsApi'
import type {
  ProductFilters,
  ProductListResponse
} from '../types/product.types'

interface UseProductsState {
  data?: ProductListResponse
  isLoading: boolean
  error?: ApiError
}

export interface UseProducts extends UseProductsState {
  refetch: () => Promise<void>
}

const initialState: UseProductsState = {
  data: undefined,
  isLoading: false,
  error: undefined
}

export const useProducts = (filters?: ProductFilters): UseProducts => {
  const [state, setState] = useState<UseProductsState>(initialState)

  const serializedFilters = useMemo(
    () => JSON.stringify(filters ?? {}),
    [filters]
  )

  const fetchProducts = useCallback(async () => {
    setState((previous) => ({ ...previous, isLoading: true, error: undefined }))

    try {
      const data = await productsApi.list(filters)
      setState({ data, isLoading: false, error: undefined })
    } catch (error) {
      setState({
        data: undefined,
        isLoading: false,
        error: error as ApiError
      })
    }
  }, [filters])

  useEffect(() => {
    fetchProducts().catch((error) => {
      setState({
        data: undefined,
        isLoading: false,
        error: error as ApiError
      })
    })
  }, [fetchProducts, serializedFilters])

  return useMemo(
    () => ({
      ...state,
      refetch: fetchProducts
    }),
    [state, fetchProducts]
  )
}

export default useProducts

