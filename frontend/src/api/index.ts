import apiClient from './axios'

// ════════════════════════════════════════════
// 掛號管理 API
// ════════════════════════════════════════════

// 病患
export const searchPatients = (q: string) =>
  apiClient.get('/registration/patients/search', { params: { q } })

export const getPatients = (params?: any) =>
  apiClient.get('/registration/patients', { params })

export const getPatient = (id: string) =>
  apiClient.get(`/registration/patients/${id}`)

export const createPatient = (data: any) =>
  apiClient.post('/registration/patients', data)

// 門診時段
export const getTodaySessions = () =>
  apiClient.get('/registration/sessions/today')

export const createSession = (data: any) =>
  apiClient.post('/registration/sessions', data)

export const getSessionQueue = (sessionId: string) =>
  apiClient.get(`/registration/sessions/${sessionId}/queue`)

// 掛號
export const createVisit = (data: any) =>
  apiClient.post('/registration/visits', data)

export const updateVisitStatus = (visitId: string, status: string) =>
  apiClient.patch(`/registration/visits/${visitId}/status`, null, { params: { status } })

// ════════════════════════════════════════════
// OPD 看診 API
// ════════════════════════════════════════════

export const getOpdQueue = (sessionId?: string) =>
  apiClient.get('/opd/queue', { params: sessionId ? { session_id: sessionId } : {} })

export const createEmr = (visitId: string, data: any) =>
  apiClient.post(`/opd/visits/${visitId}/emr`, data)

export const getEmr = (visitId: string) =>
  apiClient.get(`/opd/visits/${visitId}/emr`)

export const signEmr = (visitId: string, doctorId: string) =>
  apiClient.post(`/opd/visits/${visitId}/sign`, null, { params: { doctor_id: doctorId } })

export const addPrescription = (visitId: string, data: any) =>
  apiClient.post(`/opd/visits/${visitId}/prescriptions`, data)

export const getPrescriptions = (visitId: string) =>
  apiClient.get(`/opd/visits/${visitId}/prescriptions`)

export const getPatientHistory = (patientId: string) =>
  apiClient.get(`/opd/patients/${patientId}/history`)

// ════════════════════════════════════════════
// 藥局管理 API
// ════════════════════════════════════════════

export const getDrugs = (params?: any) =>
  apiClient.get('/pharmacy/drugs', { params })

export const createDrug = (data: any) =>
  apiClient.post('/pharmacy/drugs', data)

export const updateStock = (drugId: string, quantity: number) =>
  apiClient.patch(`/pharmacy/drugs/${drugId}/stock`, null, { params: { quantity } })

export const getLowStockDrugs = () =>
  apiClient.get('/pharmacy/drugs/low-stock')

export const getDispenseQueue = () =>
  apiClient.get('/pharmacy/dispense-queue')

// ════════════════════════════════════════════
// 批價財務 API
// ════════════════════════════════════════════

export const calculateBilling = (visitId: string) =>
  apiClient.post(`/billing/visits/${visitId}/calculate`)

export const getBilling = (visitId: string) =>
  apiClient.get(`/billing/visits/${visitId}/billing`)

export const payBilling = (visitId: string) =>
  apiClient.post(`/billing/visits/${visitId}/pay`)

export const getDailyReport = (date?: string) =>
  apiClient.get('/billing/reports/daily', { params: date ? { report_date: date } : {} })

export const getMonthlyReport = (year?: number, month?: number) =>
  apiClient.get('/billing/reports/monthly', { params: { year, month } })
