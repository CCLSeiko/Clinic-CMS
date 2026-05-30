import { Table, Tag, Button, Space } from 'antd'
import { CheckCircleOutlined } from '@ant-design/icons'

const mockQueue = [
  { key: '1', no: 'Rx001', patient: '陳小明', doctor: '王大明', drugs: ['Amoxicillin 500mg x 21粒', 'Acetaminophen 500mg x 12粒'], status: 'pending', createdAt: '09:30' },
  { key: '2', no: 'Rx002', patient: '李小華', doctor: '王大明', drugs: ['Amlodipine 5mg x 30粒'], status: 'pending', createdAt: '09:45' },
  { key: '3', no: 'Rx003', patient: '張大偉', doctor: '李明', drugs: ['Loratadine 10mg x 14粒'], status: 'dispensing', createdAt: '09:15' },
  { key: '4', no: 'Rx004', patient: '王美玲', doctor: '王大明', drugs: ['Metformin 500mg x 60粒'], status: 'completed', createdAt: '08:50' },
]

const columns = [
  { title: '處方編號', dataIndex: 'no', key: 'no' },
  { title: '病患', dataIndex: 'patient', key: 'patient' },
  { title: '醫師', dataIndex: 'doctor', key: 'doctor' },
  {
    title: '藥品',
    dataIndex: 'drugs',
    key: 'drugs',
    render: (drugs: string[]) => drugs.map((d, i) => <div key={i}>{d}</div>),
  },
  { title: '開立時間', dataIndex: 'createdAt', key: 'createdAt' },
  {
    title: '狀態',
    dataIndex: 'status',
    key: 'status',
    render: (status: string) => {
      const statusMap: Record<string, { color: string; label: string }> = {
        pending: { color: 'orange', label: '待調劑' },
        dispensing: { color: 'processing', label: '調劑中' },
        completed: { color: 'green', label: '已完成' },
      }
      const s = statusMap[status]
      return <Tag color={s.color}>{s.label}</Tag>
    },
  },
  {
    title: '操作',
    key: 'action',
    render: (_: any, record: any) => (
      <Space>
        {record.status === 'pending' && <Button type="primary" size="small" icon={<CheckCircleOutlined />}>開始調劑</Button>}
        {record.status === 'dispensing' && <Button type="primary" size="small">完成調劑</Button>}
      </Space>
    ),
  },
]

const DispensingQueue = () => <Table dataSource={mockQueue} columns={columns} pagination={false} />
export default DispensingQueue
