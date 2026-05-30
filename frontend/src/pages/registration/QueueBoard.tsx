import React from 'react'
import { Card, Row, Col, Tag, Empty, Badge, Typography } from 'antd'

const { Text } = Typography

const queueData = {
  waiting: [
    { no: 1, name: '陳小明', dept: '內科', time: '09:00' },
    { no: 2, name: '李小華', dept: '內科', time: '09:15' },
    { no: 3, name: '張大偉', dept: '內科', time: '09:30' },
    { no: 4, name: '王美玲', dept: '內科', time: '09:45' },
    { no: 5, name: '林志明', dept: '外科', time: '10:00' },
  ],
  inProgress: [
    { no: 0, name: '劉淑芬', dept: '內科', time: '08:45' },
  ],
  completed: [
    { no: -1, name: '趙國強', dept: '內科', time: '08:30' },
    { no: -2, name: '黃麗華', dept: '外科', time: '08:15' },
  ],
}

const QueueBoard = () => {
  const renderQueueCard = (title: string, data: typeof queueData.waiting, color: string, icon: React.ReactNode) => (
    <Card
      title={<span><Badge color={color} /> {title} ({data.length})</span>}
      className="h-full"
    >
      {data.length === 0 ? (
        <Empty description="無" image={Empty.PRESENTED_IMAGE_SIMPLE} />
      ) : (
        <div className="space-y-3">
          {data.map((patient) => (
            <Card
              key={patient.no}
              size="small"
              className="hover:shadow-md transition-shadow"
            >
              <div className="flex items-center justify-between">
                <div>
                  <Text strong className="text-lg mr-2">{patient.no}</Text>
                  <Text>{patient.name}</Text>
                  <Tag className="ml-2">{patient.dept}</Tag>
                </div>
                <Text type="secondary">{patient.time}</Text>
              </div>
            </Card>
          ))}
        </div>
      )}
    </Card>
  )

  return (
    <Row gutter={[16, 16]}>
      <Col xs={24} md={8}>
        {renderQueueCard('等候中', queueData.waiting, 'orange', null)}
      </Col>
      <Col xs={24} md={8}>
        {renderQueueCard('看診中', queueData.inProgress, 'green', null)}
      </Col>
      <Col xs={24} md={8}>
        {renderQueueCard('已完成', queueData.completed, 'gray', null)}
      </Col>
    </Row>
  )
}

export default QueueBoard
