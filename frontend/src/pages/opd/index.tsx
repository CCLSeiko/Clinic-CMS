import { useState } from 'react'
import { Tabs } from 'antd'
import Queue from './Queue'
import SOAPForm from './SOAPForm'
import Prescription from './Prescription'
import PatientHistory from './PatientHistory'

const OPD = () => {
  const [activeTab, setActiveTab] = useState('queue')

  return (
    <div>
      <h2 className="text-2xl font-bold mb-4">OPD 看診系統</h2>
      <Tabs activeKey={activeTab} onChange={setActiveTab} items={[
        { key: 'queue', label: '待看診佇列', children: <Queue /> },
        { key: 'soap', label: 'SOAP 病歷', children: <SOAPForm /> },
        { key: 'prescription', label: '處方輸入', children: <Prescription /> },
        { key: 'history', label: '就診紀錄', children: <PatientHistory /> },
      ]} />
    </div>
  )
}

export default OPD
