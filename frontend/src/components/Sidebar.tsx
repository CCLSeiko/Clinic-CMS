import { useNavigate, useLocation } from 'react-router-dom'
import { Menu } from 'antd'
import {
  DashboardOutlined,
  UserOutlined,
  MedicineBoxOutlined,
  ShoppingCartOutlined,
  DollarOutlined,
} from '@ant-design/icons'
import { useTheme } from '../contexts/ThemeContext'

const menuItems = [
  { key: '/', icon: <DashboardOutlined />, label: '儀表板' },
  { key: '/registration', icon: <UserOutlined />, label: '掛號管理' },
  { key: '/opd', icon: <MedicineBoxOutlined />, label: 'OPD 看診' },
  { key: '/pharmacy', icon: <ShoppingCartOutlined />, label: '藥局管理' },
  { key: '/billing', icon: <DollarOutlined />, label: '批價財務' },
]

const Sidebar = () => {
  const navigate = useNavigate()
  const location = useLocation()
  const { isDark } = useTheme()

  const selectedKey = '/' + location.pathname.split('/')[1] || '/'

  return (
    <div className={`h-full flex flex-col ${isDark ? 'bg-gray-900' : 'bg-blue-900'}`}>
      <div className="h-16 flex items-center justify-center border-b border-white/10">
        <span className="text-white text-lg font-bold tracking-wider">Clinic CMS</span>
      </div>
      <Menu
        theme="dark"
        mode="inline"
        selectedKeys={[selectedKey]}
        items={menuItems}
        onClick={({ key }) => navigate(key)}
        className="flex-1 border-none"
        style={{ background: 'transparent' }}
      />
    </div>
  )
}

export default Sidebar
