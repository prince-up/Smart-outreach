import React, { useState, useEffect } from 'react';
import { Plus, Search, Upload, Trash2, Edit2 } from 'lucide-react';
import { contactAPI } from '../services/api';
import toast from 'react-hot-toast';

export const Contacts = () => {
  const [contacts, setContacts] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    company: '',
    email: '',
    role: '',
    notes: ''
  });

  useEffect(() => {
    fetchContacts();
  }, []);

  const fetchContacts = async () => {
    try {
      setLoading(true);
      const response = await contactAPI.getAll();
      setContacts(response.data.data);
    } catch (error) {
      toast.error('Failed to load contacts');
    } finally {
      setLoading(false);
    }
  };

  const handleAddContact = async (e) => {
    e.preventDefault();
    try {
      await contactAPI.create(formData);
      toast.success('Contact added successfully');
      setFormData({ name: '', company: '', email: '', role: '', notes: '' });
      setShowForm(false);
      fetchContacts();
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to add contact');
    }
  };

  const handleSearch = async (e) => {
    const query = e.target.value;
    setSearchQuery(query);
    
    if (query.length > 0) {
      try {
        const response = await contactAPI.search(query);
        setContacts(response.data.data);
      } catch (error) {
        toast.error('Search failed');
      }
    } else {
      fetchContacts();
    }
  };

  const handleDelete = async (id) => {
    if (confirm('Are you sure you want to delete this contact?')) {
      try {
        await contactAPI.delete(id);
        toast.success('Contact deleted');
        fetchContacts();
      } catch (error) {
        toast.error('Failed to delete contact');
      }
    }
  };

  return (
    <div className="space-y-8">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-4xl font-bold">HR Contacts</h1>
          <p className="text-slate-400 mt-2">Manage your HR contacts and build outreach lists</p>
        </div>
        <button
          onClick={() => setShowForm(!showForm)}
          className="btn-primary flex items-center gap-2"
        >
          <Plus size={20} /> Add Contact
        </button>
      </div>

      {/* Search */}
      <div className="relative">
        <Search className="absolute left-4 top-3 text-slate-500" size={20} />
        <input
          type="text"
          placeholder="Search by name, email, or company..."
          value={searchQuery}
          onChange={handleSearch}
          className="input-dark w-full pl-12"
        />
      </div>

      {/* Add Contact Form */}
      {showForm && (
        <div className="card-dark p-6 rounded-xl">
          <h2 className="text-xl font-bold mb-4">Add New Contact</h2>
          <form onSubmit={handleAddContact} className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <input
              type="text"
              placeholder="Full Name"
              value={formData.name}
              onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              className="input-dark"
              required
            />
            <input
              type="text"
              placeholder="Company"
              value={formData.company}
              onChange={(e) => setFormData({ ...formData, company: e.target.value })}
              className="input-dark"
              required
            />
            <input
              type="email"
              placeholder="Email"
              value={formData.email}
              onChange={(e) => setFormData({ ...formData, email: e.target.value })}
              className="input-dark"
              required
            />
            <input
              type="text"
              placeholder="Role (e.g., HR Manager)"
              value={formData.role}
              onChange={(e) => setFormData({ ...formData, role: e.target.value })}
              className="input-dark"
            />
            <textarea
              placeholder="Notes"
              value={formData.notes}
              onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
              className="input-dark md:col-span-2"
              rows="3"
            ></textarea>
            <button type="submit" className="btn-primary md:col-span-2">
              Add Contact
            </button>
          </form>
        </div>
      )}

      {/* Contacts Table */}
      <div className="card-dark rounded-xl overflow-hidden">
        {loading ? (
          <div className="p-8 text-center">Loading contacts...</div>
        ) : contacts.length === 0 ? (
          <div className="p-8 text-center text-slate-400">No contacts found</div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-slate-900 border-b border-slate-700">
                <tr>
                  <th className="px-6 py-3 text-left">Name</th>
                  <th className="px-6 py-3 text-left">Email</th>
                  <th className="px-6 py-3 text-left">Company</th>
                  <th className="px-6 py-3 text-left">Role</th>
                  <th className="px-6 py-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody>
                {contacts.map((contact) => (
                  <tr key={contact.id} className="border-b border-slate-700 hover:bg-slate-800/50">
                    <td className="px-6 py-3">{contact.name}</td>
                    <td className="px-6 py-3 text-blue-400">{contact.email}</td>
                    <td className="px-6 py-3">{contact.company}</td>
                    <td className="px-6 py-3 text-slate-400">{contact.role}</td>
                    <td className="px-6 py-3 text-right flex justify-end gap-2">
                      <button className="p-2 hover:bg-slate-700 rounded">
                        <Edit2 size={18} className="text-blue-400" />
                      </button>
                      <button
                        onClick={() => handleDelete(contact.id)}
                        className="p-2 hover:bg-red-900/30 rounded"
                      >
                        <Trash2 size={18} className="text-red-400" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};
