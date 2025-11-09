import React from 'react'
import { Alert, Button, Typography } from 'antd'
import { ReloadOutlined } from '@ant-design/icons'
import { useProducts } from '../hooks/useProducts'
import { ProductList } from '../components/ProductList/ProductList'

const { Title, Paragraph } = Typography

export const ProductsPage: React.FC = () => {
  const { data, isLoading, error, refetch } = useProducts()

  const products = data?.data ?? []

  return (
    <section className="space-y-8">
      <header className="space-y-2 text-center md:text-left">
        <Title level={2} className="!mb-0">
          Products
        </Title>
        <Paragraph className="!mb-0 text-slate-600">
          Browse our curated catalog of products and add your favorites to the cart.
        </Paragraph>
      </header>

      {error ? (
        <Alert
          type="error"
          message="We couldn't load products right now."
          description={error.message}
          action={
            <Button icon={<ReloadOutlined />} onClick={refetch}>
              Try again
            </Button>
          }
        />
      ) : null}

      <ProductList
        products={products}
        isLoading={isLoading}
        onAddToCart={(productId) => {
          console.info('Add to cart from ProductsPage', { productId })
        }}
      />
    </section>
  )
}

export default ProductsPage

