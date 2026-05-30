import { Layout as AntLayout } from 'antd'
import { Outlet } from 'react-router-dom'
import Sidebar from './Sidebar'
import Header from './Header'
import { useTheme } from '../contexts/ThemeContext'

const { Sider, Content } = AntLayout

const Layout = () => {
  const { isDark } = useTheme()

  return (
    <AntLayout className="h-screen">
      <Sider width={220} style={{ background: 'transparent', overflow: 'auto' }}>
        <Sidebar />
      </Sider>
      <AntLayout>
        <Header />
        <Content
          className={`p-6 overflow-auto ${
            isDark ? 'bg-gray-950' : 'bg-gray-50'
          }`}
        >
          <Outlet />
        </Content>
      </AntLayout>
    </AntLayout>
  )
}

export default Layout
