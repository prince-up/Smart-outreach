import React, { useState, useEffect } from 'react';
import { Mail, Users, AlertCircle, TrendingUp } from 'lucide-react';
import { emailAPI } from '../services/api';
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend } from 'chart.js';
import { Line } from 'react-chartjs-2';
import toast from 'react-hot-toast';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend);

export const Dashboard = () => {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const response = await emailAPI.getAnalytics();
      setAnalytics(response.data);
    } catch (error) {
      toast.error('Failed to load analytics');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-12">Loading...</div>;

  const stats = [
    {
      title: 'Emails Sent',
      value: analytics?.total_emails_sent || 0,
      icon: Mail,
      color: 'blue'
    },
    {
      title: 'Success Rate',
      value: `${analytics?.success_rate || 0}%`,
      icon: TrendingUp,
      color: 'green'
    },
    {
      title: 'Failed',
      value: analytics?.failed_emails || 0,
      icon: AlertCircle,
      color: 'red'
    },
    {
      title: 'Pending',
      value: analytics?.pending_emails || 0,
      icon: Users,
      color: 'yellow'
    }
  ];

  const chartData = {
    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    datasets: [
      {
        label: 'Emails Sent',
        data: [12, 19, 3, 5, 2, 3, 9],
        borderColor: '#3B82F6',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        tension: 0.4
      }
    ]
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-4xl font-bold">Dashboard</h1>
        <p className="text-slate-400 mt-2">Welcome back! Here's your email outreach overview.</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.title} className="card-dark p-6 rounded-xl">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-slate-400 text-sm">{stat.title}</p>
                  <p className="text-3xl font-bold mt-2">{stat.value}</p>
                </div>
                <div className={`p-3 rounded-lg bg-${stat.color}-900/30`}>
                  <Icon className={`text-${stat.color}-400`} size={24} />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Chart */}
      <div className="card-dark p-6 rounded-xl">
        <h2 className="text-xl font-bold mb-6">Weekly Activity</h2>
        <Line data={chartData} options={{ responsive: true }} />
      </div>

      {/* Recent Activity */}
      <div className="card-dark p-6 rounded-xl">
        <h2 className="text-xl font-bold mb-6">Recent Emails</h2>
        <div className="space-y-4">
          <div className="flex items-center justify-between p-4 bg-slate-900 rounded-lg">
            <div>
              <p className="font-semibold">Outreach Campaign</p>
              <p className="text-sm text-slate-400">25 emails sent to HRs</p>
            </div>
            <span className="px-3 py-1 bg-green-900/30 text-green-400 rounded-full text-sm">Completed</span>
          </div>
        </div>
      </div>
    </div>
  );
};
