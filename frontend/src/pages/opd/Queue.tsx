import { Table, Tag, Button, Space } from 'antd'
import { CheckCircleOutlined, CloseCircleOutlined } from '@ant-design/icons'

const mockQueue = [
  { key: '1', no: 1, name: '陳小明', gender: '男', age: 35, dept: '內科', chiefComplaint: '頭痛、發燒', status: 'waiting' },
  { key: '2', no: 2, name: '李小華', gender: '女', age: 28, dept: '內科', chiefComplaint: '咳嗽、喉嚨痛', status: 'waiting' },
  { key: '3', no: 3, name: '張大偉', gender: '男', age: 45, dept: '外科', chiefComplaint: '右膝疼痛', status: 'waiting' },
  { key: '4', no: 4, name: '王美玲', gender: '女', age: 52, dept: '內科', chiefComplaint: '高血壓回診', status: 'in-progress' },
]

const columns = [
  { title: '序號', dataIndex: 'no', key: 'no', width: 60 },
  { title: '姓名', dataIndex: 'name', key: 'name' },
  { title: '性別', dataIndex: 'gender', key: 'gender', width: 60 },
  { title: '年齡', dataIndex: 'age', key: 'age', width: 60 },
  { title: '科別', dataIndex: 'dept', key: 'dept', width: 80 },
  { title: '主訴', dataIndex: 'chiefComplaint', key: 'chiefComplaint' },
  {
    title: '狀態',
    dataIndex: 'status',
    key: 'status',
    width: 100,
    render: (status: string) =>
      status === 'waiting' ? <Tag color="orange">等候中</Tag> : <Tag color="green">看診中</Tag>,
  },
  {
    title: '操作',
    key: 'action',
    width: 160,
    render: (_: any, record: any) => (
      <Space>
        <Button type="primary" size="small" icon={<CheckCircleOutlined />}>開始看診</Button>
        <Button size="small" icon={<CloseCircleOutlined />}>跳過</Button>
      </Space>
    ),
  },
]

const Queue = () => <Table dataSource={mockQueue} columns={columns} pagination={false} />
export default Queue
