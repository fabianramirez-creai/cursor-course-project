import React from 'react'
import { useParams } from 'react-router-dom'
import { Alert, Button, Skeleton, Typography } from 'antd'
import { ArrowLeftOutlined } from '@ant-design/icons'
import productsApi from '../services/productsApi'

const { Title, Paragraph } = Typography

export const ProductDetailPage: React.FC = () => {
  const { productId } = useParams<{ productId: string }>()

  // TODO: Move to dedicated hook with caching and loading states
  const [state, setState] = React.useState({
    isLoading: true,
    error: '',
    productName: ''
  })

  React.useEffect(() => {
    let isMounted = true
    setState((previous) => ({ ...previous, isLoading: true, error: '' }))

    productsApi
      .getById(Number(productId))
      .then((product) => {
        if (!isMounted) return
        setState({
          isLoading: false,
          error: '',
          productName: product.name
        })
      })
      .catch((error) => {
        if (!isMounted) return
        setState({
          isLoading: false,
          error: error?.message ?? 'Unknown error',
          productName: ''
        })
      })

    return () => {
      isMounted = false
    }
  }, [productId])

  return (
    <section className="space-y-6">
      <Button
        type="text"
        icon={<ArrowLeftOutlined />}
        onClick={() => window.history.back()}
      >
        Back to products
      </Button>

      {state.isLoading ? (
        <Skeleton active paragraph={{ rows: 6 }} />
      ) : state.error ? (
        <Alert type="error" message="Unable to load product" description={state.error} />
      ) : (
        <>
          <Title level={2}>{state.productName}</Title>
          <Paragraph>Product details page content will be implemented soon.</Paragraph>
        </>
      )}
    </section>
  )
}

export default ProductDetailPage

