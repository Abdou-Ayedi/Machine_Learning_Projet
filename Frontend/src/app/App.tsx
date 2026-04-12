import { useState } from 'react';
import {
  TrendingUp,
  Users,
  AlertTriangle,
  DollarSign,
  Star
} from 'lucide-react';
import {
  PieChart,
  Pie,
  BarChart,
  Bar,
  LineChart,
  Line,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Cell,
  Histogram
} from 'recharts';

export default function App() {
  const [formData, setFormData] = useState({
    age: '',
    purchaseFrequency: '',
    monetaryTotal: '',
    supportTickets: '',
    satisfactionScore: '',
    region: '',
    spendingCategory: '',
    customerType: ''
  });

  const [prediction, setPrediction] = useState<{
    riskLevel: 'low' | 'medium' | 'high';
    probability: number;
    confidence: number;
  } | null>(null);

  // Mock data
  const kpiData = {
    totalCustomers: 12458,
    churnRate: 18.4,
    avgSatisfaction: 3.8,
    avgSpend: 1245.67,
    highRiskCustomers: 2145
  };

  const loyaltyData = [
    { name: 'Loyal Customers', value: 7845, color: '#6366f1' },
    { name: 'Churned Customers', value: 4613, color: '#f43f5e' }
  ];

  const churnByRegion = [
    { region: 'North America', churn: 15 },
    { region: 'Europe', churn: 22 },
    { region: 'Asia', churn: 18 },
    { region: 'South America', churn: 25 },
    { region: 'Africa', churn: 12 }
  ];

  const tenureData = [
    { tenure: '0-6 months', risk: 75 },
    { tenure: '6-12 months', risk: 55 },
    { tenure: '1-2 years', risk: 35 },
    { tenure: '2-3 years', risk: 20 },
    { tenure: '3+ years', risk: 10 }
  ];

  const satisfactionDistribution = [
    { score: '1', count: 245 },
    { score: '2', count: 458 },
    { score: '3', count: 1245 },
    { score: '4', count: 2458 },
    { score: '5', count: 1845 }
  ];

  const rfmSegments = [
    { name: 'Champions', value: 2845, color: '#10b981' },
    { name: 'Fidèles', value: 3245, color: '#3b82f6' },
    { name: 'Potentiels', value: 2145, color: '#f59e0b' },
    { name: 'Dormants', value: 1458, color: '#ef4444' }
  ];

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const predictChurn = async () => {

    const response = await fetch("http://127.0.0.1:5000/predict",{
      method:"POST",
      headers:{
        "Content-Type":"application/json"
      },
      body: JSON.stringify(formData)
    })

    const result = await response.json()

    setPrediction({
      riskLevel: result.riskLevel,
      probability: result.probability,
      confidence: result.confidence
    })
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50">
      {/* Top Navigation Bar */}
      <nav className="bg-white border-b border-slate-200">
        <div className="max-w-[1600px] mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-purple-600 rounded-lg flex items-center justify-center">
              <TrendingUp className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-semibold text-slate-900">Gift Retail Analytics</h1>
              <p className="text-sm text-slate-500">Customer Retention Intelligence</p>
            </div>
          </div>
          <div className="text-sm text-slate-600">
            Last Updated: {new Date().toLocaleDateString()}
          </div>
        </div>
      </nav>

      <div className="max-w-[1600px] mx-auto px-6 py-8">
        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6 mb-8">
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <div className="flex items-center gap-3 mb-2">
              <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                <Users className="w-5 h-5 text-blue-600" />
              </div>
              <div className="text-sm text-slate-600">Total Customers</div>
            </div>
            <div className="text-3xl font-semibold text-slate-900">{kpiData.totalCustomers.toLocaleString()}</div>
          </div>

          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <div className="flex items-center gap-3 mb-2">
              <div className="w-10 h-10 bg-red-100 rounded-lg flex items-center justify-center">
                <AlertTriangle className="w-5 h-5 text-red-600" />
              </div>
              <div className="text-sm text-slate-600">Current Churn Rate</div>
            </div>
            <div className="text-3xl font-semibold text-slate-900">{kpiData.churnRate}%</div>
          </div>

          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <div className="flex items-center gap-3 mb-2">
              <div className="w-10 h-10 bg-amber-100 rounded-lg flex items-center justify-center">
                <Star className="w-5 h-5 text-amber-600" />
              </div>
              <div className="text-sm text-slate-600">Avg Satisfaction</div>
            </div>
            <div className="text-3xl font-semibold text-slate-900">{kpiData.avgSatisfaction}/5</div>
          </div>

          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <div className="flex items-center gap-3 mb-2">
              <div className="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
                <DollarSign className="w-5 h-5 text-green-600" />
              </div>
              <div className="text-sm text-slate-600">Avg Customer Spend</div>
            </div>
            <div className="text-3xl font-semibold text-slate-900">${kpiData.avgSpend}</div>
          </div>

          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <div className="flex items-center gap-3 mb-2">
              <div className="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
                <AlertTriangle className="w-5 h-5 text-purple-600" />
              </div>
              <div className="text-sm text-slate-600">High Risk Customers</div>
            </div>
            <div className="text-3xl font-semibold text-slate-900">{kpiData.highRiskCustomers.toLocaleString()}</div>
          </div>
        </div>

        {/* Charts Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          {/* Loyal vs Churned Pie Chart */}
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <h3 className="text-lg font-semibold text-slate-900 mb-4">Loyal vs Churned Customers</h3>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={loyaltyData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {loyaltyData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>

          {/* Churn by Region Bar Chart */}
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <h3 className="text-lg font-semibold text-slate-900 mb-4">Churn Rate by Region</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={churnByRegion}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="region" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} />
                <Tooltip />
                <Bar dataKey="churn" fill="#6366f1" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          {/* Customer Tenure vs Churn Risk Line Chart */}
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <h3 className="text-lg font-semibold text-slate-900 mb-4">Customer Tenure vs Churn Risk</h3>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={tenureData}>
                <defs>
                  <linearGradient id="colorRisk" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0.1}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="tenure" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} />
                <Tooltip />
                <Area type="monotone" dataKey="risk" stroke="#8b5cf6" fillOpacity={1} fill="url(#colorRisk)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>

          {/* Satisfaction Score Distribution */}
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <h3 className="text-lg font-semibold text-slate-900 mb-4">Satisfaction Score Distribution</h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={satisfactionDistribution}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="score" tick={{ fontSize: 12 }} label={{ value: 'Score', position: 'insideBottom', offset: -5 }} />
                <YAxis tick={{ fontSize: 12 }} label={{ value: 'Count', angle: -90, position: 'insideLeft' }} />
                <Tooltip />
                <Bar dataKey="count" fill="#3b82f6" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* ML Prediction Panel and Segment Analysis */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Machine Learning Prediction Panel */}
          <div className="lg:col-span-2 bg-white rounded-xl p-6 border border-slate-200">
            <h2 className="text-xl font-semibold text-slate-900 mb-6">Machine Learning Prediction</h2>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Age</label>
                <input
                  type="number"
                  name="age"
                  value={formData.age}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="e.g., 35"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Purchase Frequency</label>
                <input
                  type="number"
                  name="purchaseFrequency"
                  value={formData.purchaseFrequency}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="per month"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Monetary Total</label>
                <input
                  type="number"
                  name="monetaryTotal"
                  value={formData.monetaryTotal}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="$"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Support Tickets</label>
                <input
                  type="number"
                  name="supportTickets"
                  value={formData.supportTickets}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="count"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Satisfaction Score</label>
                <input
                  type="number"
                  name="satisfactionScore"
                  value={formData.satisfactionScore}
                  onChange={handleInputChange}
                  step="0.1"
                  min="1"
                  max="5"
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  placeholder="1-5"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Region</label>
                <select
                  name="region"
                  value={formData.region}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  <option value="">Select Region</option>
                  <option value="UK">UK</option>
                  <option value="Europe">Europe</option>
                  <option value="Asie">Asie</option>
                  <option value="Autre">Autre</option>
                  
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Spending Category</label>
                <select
                  name="spendingCategory"
                  value={formData.spendingCategory}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  
                  <option value="Low">Low</option>
                  <option value="Medium">Medium</option>
                  <option value="High">High</option>
                  <option value="VIP">VIP</option>

                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-slate-700 mb-2">Customer Type</label>
                <select
                  name="customerType"
                  value={formData.customerType}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  
                    <option value="Hyperactif">Hyperactif</option>
                    <option value="Régulier">Régulier</option>
                    <option value="Occasionnel">Occasionnel</option>
                    <option value="Nouveau">Nouveau</option>
                    <option value="Perdu">Perdu</option>

                </select>
              </div>
            </div>

            <button
              onClick={predictChurn}
              className="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white py-3 px-6 rounded-lg font-medium hover:from-blue-700 hover:to-purple-700 transition-all duration-200"
            >
              Predict Churn Risk
            </button>

            {/* Prediction Result Card */}
            {prediction && (
              <div className={`mt-6 p-6 rounded-xl border-2 ${
                prediction.riskLevel === 'low'
                  ? 'bg-green-50 border-green-300'
                  : prediction.riskLevel === 'medium'
                  ? 'bg-orange-50 border-orange-300'
                  : 'bg-red-50 border-red-300'
              }`}>
                <div className="flex items-center justify-between mb-4">
                  <div>
                    <h3 className="text-lg font-semibold text-slate-900">Prediction Result</h3>
                    <p className={`text-2xl font-bold mt-1 ${
                      prediction.riskLevel === 'low'
                        ? 'text-green-700'
                        : prediction.riskLevel === 'medium'
                        ? 'text-orange-700'
                        : 'text-red-700'
                    }`}>
                      {prediction.riskLevel === 'low' && 'Low Risk'}
                      {prediction.riskLevel === 'medium' && 'Medium Risk'}
                      {prediction.riskLevel === 'high' && 'High Risk'}
                    </p>
                  </div>
                  <div className={`w-16 h-16 rounded-full flex items-center justify-center ${
                    prediction.riskLevel === 'low'
                      ? 'bg-green-200'
                      : prediction.riskLevel === 'medium'
                      ? 'bg-orange-200'
                      : 'bg-red-200'
                  }`}>
                    <AlertTriangle className={`w-8 h-8 ${
                      prediction.riskLevel === 'low'
                        ? 'text-green-700'
                        : prediction.riskLevel === 'medium'
                        ? 'text-orange-700'
                        : 'text-red-700'
                    }`} />
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-white/50 rounded-lg p-4">
                    <p className="text-sm text-slate-600 mb-1">Churn Probability</p>
                    <p className="text-2xl font-semibold text-slate-900">{prediction.probability}%</p>
                  </div>
                  <div className="bg-white/50 rounded-lg p-4">
                    <p className="text-sm text-slate-600 mb-1">ML Confidence Score</p>
                    <p className="text-2xl font-semibold text-slate-900">{prediction.confidence}%</p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Customer Segment Analysis */}
          <div className="bg-white rounded-xl p-6 border border-slate-200">
            <h2 className="text-xl font-semibold text-slate-900 mb-6">Customer Segment Analysis</h2>
            <p className="text-sm text-slate-600 mb-4">RFM Segments Distribution</p>

            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={rfmSegments}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  fill="#8884d8"
                  paddingAngle={5}
                  dataKey="value"
                  label={({ name, percent }) => `${(percent * 100).toFixed(0)}%`}
                >
                  {rfmSegments.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>

            <div className="mt-6 space-y-3">
              {rfmSegments.map((segment, index) => (
                <div key={index} className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <div className="w-4 h-4 rounded" style={{ backgroundColor: segment.color }}></div>
                    <span className="text-sm text-slate-700">{segment.name}</span>
                  </div>
                  <span className="text-sm font-semibold text-slate-900">{segment.value.toLocaleString()}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
