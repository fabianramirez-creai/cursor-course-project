import React, { useCallback, useMemo } from 'react'
import { Button, Card, Col, Row, Tag, Typography } from 'antd'
import { HeartOutlined, ShoppingCartOutlined } from '@ant-design/icons'

const { Title, Paragraph, Text } = Typography
const { Meta } = Card

interface FeaturedProduct {
  id: number
  name: string
  price: number
  category: 'Electronics' | 'Home' | 'Sports'
  description: string
  image: string
}

interface TimelineStep {
  label: string
  status: 'complete' | 'current' | 'upcoming'
}

interface ProductCardProps {
  product: FeaturedProduct
  onAddToCart(productId: number): void
  onAddToWishlist(productId: number): void
}

const FALLBACK_IMAGE =
  'https://via.placeholder.com/300x200/f0f0f0/000000?text=Product+Image'

const FEATURED_PRODUCTS: ReadonlyArray<FeaturedProduct> = [
  {
    id: 1,
    name: 'Laptop HP Pavilion',
    price: 899.99,
    category: 'Electronics',
    description: 'High performance laptop perfect for work and entertainment.',
    image: 'https://via.placeholder.com/300x200/1890ff/white?text=Laptop'
  },
  {
    id: 2,
    name: 'iPhone 15 Pro',
    price: 999.99,
    category: 'Electronics',
    description: 'Latest iPhone model with advanced camera system.',
    image: 'https://via.placeholder.com/300x200/52c41a/white?text=iPhone'
  },
  {
    id: 3,
    name: 'Coffee Maker Deluxe',
    price: 159.99,
    category: 'Home',
    description: 'Premium coffee maker for the perfect morning brew.',
    image: 'https://via.placeholder.com/300x200/f5222d/white?text=Coffee'
  },
  {
    id: 4,
    name: 'Running Shoes Pro',
    price: 129.99,
    category: 'Sports',
    description: 'Comfortable running shoes for professional athletes.',
    image: 'https://via.placeholder.com/300x200/722ed1/white?text=Shoes'
  },
  {
    id: 5,
    name: 'Wireless Headphones',
    price: 79.99,
    category: 'Electronics',
    description: 'Premium sound quality with noise cancellation.',
    image: 'https://via.placeholder.com/300x200/fa8c16/white?text=Headphones'
  },
  {
    id: 6,
    name: 'Smart Watch',
    price: 249.99,
    category: 'Electronics',
    description: 'Track your fitness and stay connected.',
    image: 'https://via.placeholder.com/300x200/13c2c2/white?text=Watch'
  }
] as const

const TIMELINE_STEPS: ReadonlyArray<TimelineStep> = [
  { label: 'Day 1: Clean Architecture (Backend)', status: 'complete' },
  { label: 'Day 2: Products Feature (Frontend)', status: 'current' },
  { label: 'Day 3: Orders & Cart', status: 'upcoming' },
  { label: 'Day 4: Authentication', status: 'upcoming' }
] as const

const getCategoryColor = (category: FeaturedProduct['category']): string => {
  switch (category) {
    case 'Home':
      return 'volcano'
    case 'Sports':
      return 'purple'
    default:
      return 'blue'
  }
}

const formatCurrency = (value: number): string =>
  new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD'
  }).format(value)

const ProductCard: React.FC<ProductCardProps> = React.memo(
  ({ product, onAddToCart, onAddToWishlist }) => (
    <Card
      hoverable
      className="h-full"
      cover={
        <div className="h-[200px] overflow-hidden">
          <img
            alt={product.name}
            src={product.image}
            loading="lazy"
            onError={(event) => {
              event.currentTarget.src = FALLBACK_IMAGE
            }}
            className="h-full w-full object-cover"
          />
        </div>
      }
      actions={[
        <Button
          key="cart"
          type="primary"
          icon={<ShoppingCartOutlined />}
          size="small"
          onClick={() => onAddToCart(product.id)}
        >
          Add to Cart
        </Button>,
        <Button
          key="wishlist"
          icon={<HeartOutlined />}
          size="small"
          onClick={() => onAddToWishlist(product.id)}
        >
          Wishlist
        </Button>
      ]}
    >
      <Meta
        title={
          <div className="space-y-2">
            <div>{product.name}</div>
            <Tag color={getCategoryColor(product.category)}>
              {product.category}
            </Tag>
          </div>
        }
        description={
          <div className="space-y-2 text-slate-600">
            <Paragraph ellipsis={{ rows: 2 }} className="!mb-0">
              {product.description}
            </Paragraph>
            <Title level={4} className="!mb-0 !text-blue-600">
              {formatCurrency(product.price)}
            </Title>
          </div>
        }
      />
    </Card>
  )
)

ProductCard.displayName = 'ProductCard'

const HomePage: React.FC = () => {
  const products = useMemo(() => FEATURED_PRODUCTS, [])

  const handleAddToCart = useCallback((productId: number) => {
    // TODO: Replace with cart feature mutation once API is ready
    console.info('Add to cart requested', { productId })
  }, [])

  const handleAddToWishlist = useCallback((productId: number) => {
    // TODO: Replace with wishlist feature mutation once available
    console.info('Add to wishlist requested', { productId })
  }, [])

  return (
    <div className="space-y-16">
      <section className="rounded-xl bg-gradient-to-br from-blue-500 to-blue-700 py-16 text-center text-white shadow-sm">
        <Title level={1} className="!mb-4 !text-white">
          Welcome to E-commerce Evolution
        </Title>
        <Paragraph className="mx-auto max-w-2xl text-lg !text-white/90">
          This is the base project that will evolve into a full-featured
          e-commerce platform.
        </Paragraph>
        <Text className="text-white/80">
          🚀 Day 2: We&apos;ll connect these products with the real API.
        </Text>
      </section>

      <section>
        <div className="mb-6 flex flex-wrap items-center justify-between gap-4">
          <Title level={2} className="!mb-0">
            Featured Products
          </Title>
          <Button type="link" size="small" className="px-0 text-blue-600">
            View all products
          </Button>
        </div>
        <Row gutter={[24, 24]}>
          {products.map((product) => (
            <Col key={product.id} xs={24} sm={12} md={8} lg={6}>
              <ProductCard
                product={product}
                onAddToCart={handleAddToCart}
                onAddToWishlist={handleAddToWishlist}
              />
            </Col>
          ))}
        </Row>
      </section>

      <section className="rounded-xl bg-white p-10 text-center shadow-sm">
        <Title level={3} className="!mb-10">
          Project Evolution Timeline
        </Title>
        <Row gutter={[24, 16]} justify="center">
          {TIMELINE_STEPS.map((step) => (
            <Col key={step.label} xs={24} sm={12} md={6}>
              <Tag
                className="w-full px-6 py-3 text-base"
                color={
                  step.status === 'complete'
                    ? 'processing'
                    : step.status === 'current'
                    ? 'blue'
                    : 'default'
                }
              >
                {step.label}
              </Tag>
            </Col>
          ))}
        </Row>
      </section>
    </div>
  )
}

export default HomePage

