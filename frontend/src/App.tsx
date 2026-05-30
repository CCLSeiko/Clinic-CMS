import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import Registration from './pages/registration'
import OPD from './pages/opd'
import Pharmacy from './pages/pharmacy'
import Billing from './pages/billing'

const App = () => {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/registration" element={<Registration />} />
        <Route path="/opd" element={<OPD />} />
        <Route path="/pharmacy" element={<Pharmacy />} />
        <Route path="/billing" element={<Billing />} />
      </Route>
    </Routes>
  )
}

export default App
