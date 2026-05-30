import { useState } from 'react'
import { Tabs } from 'antd'
import DrugList from './DrugList'
import DispensingQueue from './DispensingQueue'
import Inventory from './Inventory'

const Pharmacy = () => {
  const [activeTab, setActiveTab] = useState('queue')

  return (
    <div>
      <h2 className="text-2xl font-bold mb-4">藥局管理</h2>
      <Tabs activeKey={activeTab} onChange={setActiveTab} items={[
        { key: 'queue', label: '調劑佇列', children: <DispensingQueue /> },
        { key: 'drugs', label: '藥品列表', children: <DrugList /> },
        { key: 'inventory', label: '庫存管理', children: <Inventory /> },
      ]} />
    </div>
  )
}

export default Pharmacy
