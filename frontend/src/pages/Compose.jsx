import React, { useState, useEffect } from 'react';
import { Send, Wand2 } from 'lucide-react';
import { emailAPI, contactAPI } from '../services/api';
import toast from 'react-hot-toast';

export const Compose = () => {
  const [contacts, setContacts] = useState([]);
  const [selectedContacts, setSelectedContacts] = useState([]);
  const [templates, setTemplates] = useState([]);
  const [formData, setFormData] = useState({
    subject: '',
    body: '',
    selectedTemplate: ''
  });
  const [loading, setLoading] = useState(false);
  const [aiLoading, setAiLoading] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [contactsRes, templatesRes] = await Promise.all([
        contactAPI.getAll(),
        emailAPI.getDefaultTemplates()
      ]);
      setContacts(contactsRes.data.data);
      setTemplates(templatesRes.data.data);
    } catch (error) {
      toast.error('Failed to load data');
    }
  };

  const handleTemplateSelect = (template) => {
    setFormData({
      ...formData,
      selectedTemplate: template.name,
      subject: template.subject,
      body: template.body
    });
    toast.success('Template applied');
  };

  const handleGenerateAI = async () => {
    setAiLoading(true);
    try {
      const response = await emailAPI.generateEmail({
        role: 'internship',
        tone: 'professional',
        extra_info: 'Interested in full-stack development opportunities'
      });
      setFormData({
        ...formData,
        subject: response.data.subject,
        body: response.data.body
      });
      toast.success('Email generated using AI');
    } catch (error) {
      toast.error('Failed to generate email');
    } finally {
      setAiLoading(false);
    }
  };

  const handleSendEmails = async (e) => {
    e.preventDefault();

    if (selectedContacts.length === 0) {
      toast.error('Please select at least one contact');
      return;
    }

    setLoading(true);
    try {
      await emailAPI.send({
        template: {
          subject: formData.subject,
          body: formData.body,
          variables: ['{{name}}', '{{company}}', '{{role}}']
        },
        hr_ids: selectedContacts
      });
      toast.success(`Emails queued for sending to ${selectedContacts.length} recipients`);
      setSelectedContacts([]);
      setFormData({ subject: '', body: '', selectedTemplate: '' });
    } catch (error) {
      toast.error('Failed to send emails');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-4xl font-bold">Compose Email</h1>
        <p className="text-slate-400 mt-2">Create and send personalized emails to multiple HR contacts</p>
      </div>

      {/* Templates */}
      <div className="card-dark p-6 rounded-xl">
        <h2 className="text-xl font-bold mb-4">Email Templates</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {templates.map((template) => (
            <button
              key={template.name}
              onClick={() => handleTemplateSelect(template)}
              className="p-4 bg-slate-900 border border-slate-700 rounded-lg hover:border-blue-500 transition text-left"
            >
              <p className="font-semibold text-blue-400">{template.name}</p>
              <p className="text-sm text-slate-400 mt-2">{template.category}</p>
            </button>
          ))}
        </div>
      </div>

      {/* Email Composer */}
      <form onSubmit={handleSendEmails} className="card-dark p-6 rounded-xl space-y-4">
        {/* Subject */}
        <div>
          <label className="block text-sm font-medium text-slate-300 mb-2">Subject</label>
          <input
            type="text"
            placeholder="Email subject with variables: {{name}}, {{company}}, {{role}}"
            value={formData.subject}
            onChange={(e) => setFormData({ ...formData, subject: e.target.value })}
            className="input-dark w-full"
            required
          />
        </div>

        {/* Body */}
        <div>
          <div className="flex items-center justify-between mb-2">
            <label className="block text-sm font-medium text-slate-300">Email Body</label>
            <button
              type="button"
              onClick={handleGenerateAI}
              disabled={aiLoading}
              className="flex items-center gap-2 text-sm text-blue-400 hover:text-blue-300"
            >
              <Wand2 size={16} /> {aiLoading ? 'Generating...' : 'Generate with AI'}
            </button>
          </div>
          <textarea
            placeholder="Email body. Use {{name}}, {{company}}, {{role}} for personalization"
            value={formData.body}
            onChange={(e) => setFormData({ ...formData, body: e.target.value })}
            className="input-dark w-full"
            rows="10"
            required
          ></textarea>
        </div>

        {/* Contact Selection */}
        <div>
          <label className="block text-sm font-medium text-slate-300 mb-2">
            Select Contacts ({selectedContacts.length} selected)
          </label>
          <div className="bg-slate-900 rounded-lg p-4 max-h-64 overflow-y-auto border border-slate-700">
            {contacts.map((contact) => (
              <label key={contact.id} className="flex items-center gap-3 p-2 cursor-pointer hover:bg-slate-800">
                <input
                  type="checkbox"
                  checked={selectedContacts.includes(contact.id)}
                  onChange={(e) => {
                    if (e.target.checked) {
                      setSelectedContacts([...selectedContacts, contact.id]);
                    } else {
                      setSelectedContacts(selectedContacts.filter(id => id !== contact.id));
                    }
                  }}
                  className="rounded"
                />
                <div>
                  <p className="font-medium">{contact.name}</p>
                  <p className="text-sm text-slate-400">{contact.email} • {contact.company}</p>
                </div>
              </label>
            ))}
          </div>
        </div>

        {/* Send Button */}
        <button
          type="submit"
          disabled={loading}
          className="btn-primary w-full flex items-center justify-center gap-2 mt-6"
        >
          <Send size={20} /> {loading ? 'Sending...' : 'Send Emails'}
        </button>
      </form>
    </div>
  );
};
