export type ISODateString = string
export type ISODateTimeString = string

export type CurrencyCode = 'USD' | 'EUR' | 'GBP' | 'MXN'

export interface Money {
  amount: number
  currency: CurrencyCode
  formatted?: string
}

export interface PaginationParams {
  page?: number
  perPage?: number
  sortBy?: string
  sortOrder?: 'asc' | 'desc'
  search?: string
  filters?: Record<string, string | number | boolean>
}

export interface PaginatedResult<T> {
  data: ReadonlyArray<T>
  meta: {
    page: number
    perPage: number
    totalItems: number
    totalPages: number
    hasPreviousPage: boolean
    hasNextPage: boolean
  }
}

export interface ApiError {
  message: string
  status: number
  code?: string
  details?: unknown
  requestId?: string
  timestamp?: ISODateTimeString
}

export interface ApiResponse<T> {
  data: T
  message?: string
  metadata?: Record<string, unknown>
}

export type ProductCategory =
  | 'Electronics'
  | 'Home'
  | 'Sports'
  | 'Fashion'
  | 'Beauty'
  | 'Toys'
  | 'Other'

export interface ProductImage {
  url: string
  altText: string
  isPrimary?: boolean
}

export interface ProductInventory {
  sku: string
  quantityAvailable: number
  isBackorderable: boolean
  allowPreorder: boolean
  minPurchaseQuantity: number
  maxPurchaseQuantity?: number
}

export interface ProductVariant {
  id: number
  name: string
  optionValues: Record<string, string>
  price: Money
  inventory: ProductInventory
  image?: ProductImage
}

export interface ProductRatingSummary {
  average: number
  count: number
}

export interface Product {
  id: number
  slug: string
  name: string
  description: string
  category: ProductCategory
  tags: ReadonlyArray<string>
  images: ReadonlyArray<ProductImage>
  price: Money
  compareAtPrice?: Money
  variants: ReadonlyArray<ProductVariant>
  inventory: ProductInventory
  rating?: ProductRatingSummary
  attributes?: Record<string, string | number | boolean>
  metadata?: Record<string, unknown>
  isActive: boolean
  createdAt: ISODateTimeString
  updatedAt: ISODateTimeString
}

export type ProductSummary = Pick<
  Product,
  'id' | 'slug' | 'name' | 'category' | 'price' | 'images' | 'rating'
>

export type UserRole = 'customer' | 'admin' | 'manager' | 'support'

export interface UserAddress {
  id: number
  label: string
  recipientName: string
  addressLine1: string
  addressLine2?: string
  city: string
  state: string
  postalCode: string
  country: string
  phone?: string
  isDefault: boolean
}

export interface UserPreferences {
  newsletterOptIn: boolean
  marketingOptIn: boolean
  preferredCurrency: CurrencyCode
  language: string
}

export interface User {
  id: number
  email: string
  firstName: string
  lastName: string
  role: UserRole
  avatarUrl?: string
  phoneNumber?: string
  isActive: boolean
  addresses: ReadonlyArray<UserAddress>
  preferences?: UserPreferences
  createdAt: ISODateTimeString
  updatedAt: ISODateTimeString
}

export interface LoginRequest {
  email: string
  password: string
  rememberMe?: boolean
}

export interface RegisterRequest {
  email: string
  password: string
  confirmPassword: string
  firstName: string
  lastName: string
  acceptTerms: boolean
}

export interface AuthTokens {
  accessToken: string
  refreshToken: string
  expiresAt: ISODateTimeString
  tokenType: 'Bearer'
}

export interface AuthResponse {
  tokens: AuthTokens
  user: User
}

export type OrderStatus =
  | 'pending'
  | 'confirmed'
  | 'processing'
  | 'shipped'
  | 'delivered'
  | 'cancelled'
  | 'refunded'

export type PaymentStatus = 'unpaid' | 'paid' | 'refunded' | 'failed'

export type PaymentMethod =
  | 'credit_card'
  | 'debit_card'
  | 'paypal'
  | 'bank_transfer'
  | 'cash_on_delivery'

export interface OrderTotals {
  subtotal: Money
  discountTotal: Money
  taxTotal: Money
  shippingTotal: Money
  grandTotal: Money
}

export interface OrderItem {
  id: number
  productId: number
  productName: string
  productSlug: string
  quantity: number
  unitPrice: Money
  discount?: Money
  total: Money
  image?: ProductImage
  variant?: ProductVariant
}

export interface OrderShipment {
  carrier: string
  serviceLevel: string
  trackingNumber?: string
  shippedAt?: ISODateTimeString
  deliveredAt?: ISODateTimeString
}

export interface Order {
  id: number
  orderNumber: string
  userId: number
  status: OrderStatus
  paymentStatus: PaymentStatus
  paymentMethod: PaymentMethod
  items: ReadonlyArray<OrderItem>
  totals: OrderTotals
  shippingAddress: UserAddress
  billingAddress: UserAddress
  notes?: string
  shipments: ReadonlyArray<OrderShipment>
  placedAt: ISODateTimeString
  updatedAt: ISODateTimeString
  cancelledAt?: ISODateTimeString
}

export interface CartItem {
  id: number
  product: ProductSummary
  variantId?: number
  quantity: number
  unitPrice: Money
  lineTotal: Money
  addedAt: ISODateTimeString
  metadata?: Record<string, unknown>
}

export interface CartTotals {
  items: Money
  discount: Money
  tax: Money
  shipping: Money
  grandTotal: Money
}

export interface Cart {
  id: number
  userId?: number
  items: ReadonlyArray<CartItem>
  totals: CartTotals
  currency: CurrencyCode
  updatedAt: ISODateTimeString
}

export interface WishlistItem {
  id: number
  product: ProductSummary
  addedAt: ISODateTimeString
}

export interface Wishlist {
  id: number
  userId: number
  items: ReadonlyArray<WishlistItem>
  updatedAt: ISODateTimeString
}

export type AsyncStatus = 'idle' | 'loading' | 'success' | 'error'

export interface AsyncState<T> {
  status: AsyncStatus
  data?: T
  error?: ApiError
}

