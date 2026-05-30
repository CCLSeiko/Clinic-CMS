import { useState } from 'react'
import { Tabs, Button } from 'antd'
import { PlusOutlined } from '@ant-design/icons'
import PatientList from './PatientList'
import AddPatient from './AddPatient'
import QueueBoard from './QueueBoard'

const Registration = () => {
  const [activeTab, setActiveTab] = useState('queue')

  return (
    <div>
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-bold m-0">掛號管理</h2>
        <Button type="primary" icon={<PlusOutlined />}>新增掛號</Button>
      </div>
      <Tabs activeKey={activeTab} onChange={setActiveTab} items={[
        { key: 'queue', label: '門診佇列', children: <QueueBoard /> },
        { key: 'patients', label: '病患查詢', children: <PatientList /> },
        { key: 'add', label: '新增病患', children: <AddPatient /> },
      ]} />
    </div>
  )
}

export default Registration
