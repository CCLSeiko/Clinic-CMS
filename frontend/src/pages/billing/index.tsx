import { useState } from 'react'
import { Tabs } from 'antd'
import BillingDetail from './BillingDetail'
import Checkout from './Checkout'
import Reports from './Reports'

const Billing = () => {
  const [activeTab, setActiveTab] = useState('checkout')

  return (
    <div>
      <h2 className="text-2xl font-bold mb-4">批價財務</h2>
      <Tabs activeKey={activeTab} onChange={setActiveTab} items={[
        { key: 'checkout', label: '結帳', children: <Checkout /> },
        { key: 'detail', label: '批價明細', children: <BillingDetail /> },
        { key: 'reports', label: '報表', children: <Reports /> },
      ]} />
    </div>
  )
}

export default Billing
